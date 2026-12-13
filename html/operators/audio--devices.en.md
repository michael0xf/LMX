# Devices and streams

Devices and streams — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A device connects a PCM stream to playback or capture. Select direction and format, prepare a configuration, initialize the device and start it. After stopping, release the device and application-owned contexts.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lm2) · [Example](../../docs/core_catalog/bindings/help/media_miniaudio.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L40562) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lm2) · [Example](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#example) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L58765) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

<a id="purpose-devices"></a>
## Devices and streams


<a id="family-audio-device"></a>
### Device

| Arguments | Meaning and use |
| --- | --- |
| `pDevice`, `devid` | miniaudio device state or SDL device ID. |
| `stream`, `streams`, `num_streams` | An SDL audio stream, or an array of `num_streams` streams to bind to a device. |
| `spec`, `src_spec`, `dst_spec`, `pConfig` | Format, channels, sample rate and device/stream-side settings. |
| `buf`, `len` | Audio buffer and its size in bytes for an SDL stream. |
| `callback`, `userdata` | Stream-processing callback and its user data. |
| `chmap`, `count`, `gain` | `chmap` maps channels and `count` is its entry count; `gain` is linear stream gain. |

- [`audio\AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L58809)

  Use this function to query if an audio device is paused.

  **Result:** true if device is valid and paused, false otherwise.

  **Call shape [`SDL_AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L58809):**

  ```lm2
  audio\sdl\AudioDevicePaused(input_devid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike in SDL2, audio devices start in an _unpaused_ state, since an app
  has to bind a stream before any audio will flow.

  Physical devices can not be paused or unpaused, only logical devices
  created through SDL_OpenAudioDevice() can be. Physical and invalid device
  IDs will report themselves as unpaused here.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PauseAudioDevice
  sa: SDL_ResumeAudioDevice

  </details>

  **C implementation:** [SDL_audio.c:1986](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1986)

  Source: [SDL_audio.h:837](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-837) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802) · [SDL_audio.h:857](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-857) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e2a3bd8cf223127f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_AudioDevicePaused](https://wiki.libsdl.org/SDL3/SDL_AudioDevicePaused) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L59540)

  Use this function to query if an audio device associated with a stream is paused.

  **Result:** true if device is valid and paused, false otherwise.

  **Call shape [`SDL_AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L59540):**

  ```lm2
  audio\sdl\AudioStreamDevicePaused(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike in SDL2, audio devices start in an _unpaused_ state, since an app
  has to bind a stream before any audio will flow.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PauseAudioStreamDevice
  sa: SDL_ResumeAudioStreamDevice

  </details>

  **C implementation:** [SDL_audio.c:2329](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2329)

  Source: [SDL_audio.h:1771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1771) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533) · [SDL_audio.h:1788](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1788) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2be7209912e320ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_AudioStreamDevicePaused](https://wiki.libsdl.org/SDL3/SDL_AudioStreamDevicePaused) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59074)

  Bind a single audio stream to an audio device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59074):**

  ```lm2
  audio\sdl\BindAudioStream(input_devid input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a convenience function, equivalent to calling
  `SDL_BindAudioStreams(devid, &stream, 1)`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BindAudioStreams
  sa: SDL_UnbindAudioStream
  sa: SDL_GetAudioStreamDevice

  </details>

  **C implementation:** [SDL_audio.c:2140](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2140)

  Source: [SDL_audio.h:978](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-978) · [LMX adapter: audio.lm2:59065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59065) · [SDL_audio.h:997](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-997) · [LMX adapter: audio.lm2:59065](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59065)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_352134462101df2b).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_BindAudioStream](https://wiki.libsdl.org/SDL3/SDL_BindAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59090)

  Bind a list of audio streams to an audio device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59090):**

  ```lm2
  audio\sdl\BindAudioStreams(input_devid input_streams input_num_streams)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Audio data will flow through any bound streams. For a playback device, data
  for all bound streams will be mixed together and fed to the device. For a
  recording device, a copy of recorded data will be provided to each bound
  stream.

  Audio streams can only be bound to an open device. This operation is
  atomic--all streams bound in the same call will start processing at the
  same time, so they can stay in sync. Also: either all streams will be bound
  or none of them will be.

  It is an error to bind an already-bound stream; it must be explicitly
  unbound first.

  Binding a stream to a device will set its output format for playback
  devices, and its input format for recording devices, so they match the
  device's settings. The caller is welcome to change the other end of the
  stream's format at any time with SDL_SetAudioStreamFormat(). If the other
  end of the stream's format has never been set (the audio stream was created
  with a NULL audio spec), this function will set it to match the device
  end's format.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BindAudioStreams
  sa: SDL_UnbindAudioStream
  sa: SDL_GetAudioStreamDevice

  </details>

  **C implementation:** [SDL_audio.c:2050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2050)

  Source: [SDL_audio.h:938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-938) · [LMX adapter: audio.lm2:59079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59079) · [SDL_audio.h:976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-976) · [LMX adapter: audio.lm2:59079](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59079)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_fc1fbdc66ccff967).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_BindAudioStreams](https://wiki.libsdl.org/SDL3/SDL_BindAudioStreams) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59547)

  Clear any pending data in the stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59547):**

  ```lm2
  audio\sdl\ClearAudioStream(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This drops any queued data, so there will be nothing to read from the
  stream until more is added.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioStreamAvailable
  sa: SDL_GetAudioStreamData
  sa: SDL_GetAudioStreamQueued
  sa: SDL_PutAudioStreamData

  </details>

  **C implementation:** [SDL_audiocvt.c:1497](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1497)

  Source: [SDL_audio.h:1703](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1703) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533) · [SDL_audio.h:1722](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1722) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_721834a4fde3916c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_ClearAudioStream](https://wiki.libsdl.org/SDL3/SDL_ClearAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58846)

  Close a previously-opened audio device.

  **Call shape [`SDL_CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58846):**

  ```lm2
  audio\sdl\CloseAudioDevice(input_devid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application should close open audio devices once they are no longer
  needed.

  This function may block briefly while pending audio data is played by the
  hardware, so that applications don't drop the last buffer of data they
  supplied if terminating immediately afterwards.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenAudioDevice

  </details>

  **C implementation:** [SDL_audio.c:1725](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1725)

  Source: [SDL_audio.h:917](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-917) · [LMX adapter: audio.lm2:58841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58841) · [SDL_audio.h:936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-936) · [LMX adapter: audio.lm2:58841](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58841)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_a90f4f058356793d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_CloseAudioDevice](https://wiki.libsdl.org/SDL3/SDL_CloseAudioDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59611)

  Create a new audio stream.

  **Result:** a new audio stream on success or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59611):**

  ```lm2
  audio\sdl\CreateAudioStream(input_src_spec input_dst_spec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Note that `src_spec` or `dst_spec` may be NULL, but any attempts to
  put or get data from an audio stream will fail until it has valid
  specs assigned to both ends of the stream. Specs can be assigned later
  through SDL_SetAudioStreamFormat(), or binding the stream to an audio
  device (which will set the format of only the input or output,
  depending on what kind of device the stream was bound to).

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PutAudioStreamData
  sa: SDL_GetAudioStreamData
  sa: SDL_GetAudioStreamAvailable
  sa: SDL_FlushAudioStream
  sa: SDL_ClearAudioStream
  sa: SDL_SetAudioStreamFormat
  sa: SDL_DestroyAudioStream

  </details>

  **C implementation:** [SDL_audiocvt.c:439](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-439)

  Source: [SDL_audio.h:1057](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1057) · [LMX adapter: audio.lm2:59603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59603) · [SDL_audio.h:1084](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1084) · [LMX adapter: audio.lm2:59603](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59603)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3feb93ecc7182f9f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_CreateAudioStream](https://wiki.libsdl.org/SDL3/SDL_CreateAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59592)

  Free an audio stream.

  **Call shape [`SDL_DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59592):**

  ```lm2
  audio\sdl\DestroyAudioStream(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will release all allocated data, including any audio that is still
  queued. You do not need to manually clear the stream first.

  If this stream was bound to an audio device, it is unbound during this
  call. If this stream was created with SDL_OpenAudioDeviceStream, the audio
  device that was opened alongside this stream's creation will be closed,
  too.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CreateAudioStream

  </details>

  **C implementation:** [SDL_audiocvt.c:1514](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1514)

  Source: [SDL_audio.h:1988](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1988) · [LMX adapter: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59587) · [SDL_audio.h:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2007) · [LMX adapter: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_bcef1a17fb144cdb).

  **Further reading:** [DevDocs: Memory management (related C reference)](https://devdocs.io/c/memory) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_DestroyAudioStream](https://wiki.libsdl.org/SDL3/SDL_DestroyAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59555)

  Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59555):**

  ```lm2
  audio\sdl\FlushAudioStream(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  It is legal to add more data to a stream after flushing, but there may be
  audio gaps in the output. Generally this is intended to signal the end of
  input, so the complete output becomes available.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PutAudioStreamData

  </details>

  **C implementation:** [SDL_audiocvt.c:1080](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1080)

  Source: [SDL_audio.h:1683](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1683) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533) · [SDL_audio.h:1701](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1701) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b11485df7eac7eef).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_FlushAudioStream](https://wiki.libsdl.org/SDL3/SDL_FlushAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59142)

  Get the current channel map of an audio device.

  **Result:** an array of the current channel mapping, with as many elements as
  the current output spec's channels, or NULL if default. This
  should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59142):**

  ```lm2
  audio\sdl\GetAudioDeviceChannelMap(input_devid input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Channel maps are optional; most things do not need them, instead passing
  data in the [order that SDL expects](CategoryAudio#channel-layouts).

  Audio devices usually have no remapping applied. This is represented by
  returning NULL, and does not signify an error.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **C implementation:** [SDL_audio.c:1654](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1654)

  Source: [SDL_audio.h:640](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-640) · [LMX adapter: audio.lm2:59132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59132) · [SDL_audio.h:661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-661) · [LMX adapter: audio.lm2:59132](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59132)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_8e815cdd4ccb7b0e).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioDeviceChannelMap](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceChannelMap) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L59060)

  Get the current audio format of a specific audio device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L59060):**

  ```lm2
  audio\sdl\GetAudioDeviceFormat(input_devid input_spec input_sample_frames)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  For an opened device, this will report the format the device is currently
  using. If the device isn't yet opened, this will report the device's
  preferred format (or a reasonable default if this can't be determined).

  You may also specify SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK or
  SDL_AUDIO_DEVICE_DEFAULT_RECORDING here, which is useful for getting a
  reasonable recommendation before opening the system-recommended default
  device.

  You can also use this to request the current device buffer size. This is
  specified in sample frames and represents the amount of data SDL will feed
  to the physical hardware in each chunk. This can be converted to
  milliseconds of audio with the following equation:

  `ms = (int) ((((Sint64) frames) * 1000) / spec.freq);`

  Buffer size is only important if you need low-level control over the audio
  playback timing. Most apps do not need this.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_audio.c:1634](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1634)

  Source: [SDL_audio.h:605](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-605) · [LMX adapter: audio.lm2:59049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59049) · [SDL_audio.h:638](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-638) · [LMX adapter: audio.lm2:59049](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59049)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_eefb483c0ed77788).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioDeviceFormat](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L58798)

  Get the gain of an audio device.

  **Result:** the gain of the device or -1.0f on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L58798):**

  ```lm2
  audio\sdl\GetAudioDeviceGain(input_devid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The gain of a device is its volume; a larger gain means a louder output,
  with a gain of zero being silence.

  Audio devices default to a gain of 1.0f (no change in output).

  Physical devices may not have their gain changed, only logical devices, and
  this function will always return -1.0f when used on physical devices.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioDeviceGain

  </details>

  **C implementation:** [SDL_audio.c:1998](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1998)

  Source: [SDL_audio.h:859](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-859) · [LMX adapter: audio.lm2:58791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58791) · [SDL_audio.h:880](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-880) · [LMX adapter: audio.lm2:58791](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58791)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_06f694c20da42558).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioDeviceGain](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceGain) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L58787)

  Get the human-readable name of a specific audio device.

  **Result:** the name of the audio device, or NULL on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L58787):**

  ```lm2
  audio\sdl\GetAudioDeviceName(input_devid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  **WARNING**: this function will work with SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK
  and SDL_AUDIO_DEVICE_DEFAULT_RECORDING, returning the current default
  physical devices' names. However, as the default device may change at any
  time, it is likely better to show a generic name to the user, like "System
  default audio device" or perhaps "default [currently %s]". Do not store
  this name to disk to reidentify the device in a later run of the program,
  as the default might change in general, and the string will be the name of
  a specific device and not the abstract system default.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioPlaybackDevices
  sa: SDL_GetAudioRecordingDevices

  </details>

  **C implementation:** [SDL_audio.c:1592](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1592)

  Source: [SDL_audio.h:580](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-580) · [LMX adapter: audio.lm2:58780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58780) · [SDL_audio.h:603](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-603) · [LMX adapter: audio.lm2:58780](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58780)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0de607fa1d3848d9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioDeviceName](https://wiki.libsdl.org/SDL3/SDL_GetAudioDeviceName) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L59522)

  Get the number of converted/resampled bytes available.

  **Result:** the number of converted/resampled bytes available or -1 on
  failure; call SDL_GetError() for more information.

  **Call shape [`SDL_GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L59522):**

  ```lm2
  audio\sdl\GetAudioStreamAvailable(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The stream may be buffering data behind the scenes until it has enough to
  resample correctly, so this number might be lower than what you expect, or
  even be zero. Add more data or flush the stream if you need the data now.

  If the stream has so much data that it would overflow an int, the return
  value is clamped to a maximum value, but no queued data is lost; if there
  are gigabytes of data queued, the app might need to read some of it with
  SDL_GetAudioStreamData before this function's return value is no longer
  clamped.

  number of converted/resampled bytes available for output

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioStreamData
  sa: SDL_PutAudioStreamData

  </details>

  **C implementation:** [SDL_audiocvt.c:1454](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1454)

  Source: [SDL_audiocvt.c:1453](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1453) · [SDL_audio.h:1617](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1617) · [LMX adapter: audio.lm2:59514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e6a6bca08bba3382).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamAvailable](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamAvailable) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59341)

  Get converted/resampled data from the stream.

  **Result:** the number of bytes read from the stream or -1 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59341):**

  ```lm2
  audio\sdl\GetAudioStreamData(input_stream input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The input/output data format/channels/samplerate is specified when creating
  the stream, and can be changed after creation by calling
  SDL_SetAudioStreamFormat.

  Note that any conversion and resampling necessary is done during this call,
  and SDL_PutAudioStreamData simply queues unconverted data for later. This
  is different than SDL2, where that work was done while inputting new data
  to the stream and requesting the output just copied the converted data.

  threadsafety: It is safe to call this function from any thread, but if the
  stream has a callback set, the caller might need to manage
  extra locking.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClearAudioStream
  sa: SDL_GetAudioStreamAvailable
  sa: SDL_PutAudioStreamData

  </details>

  **C implementation:** [SDL_audiocvt.c:1448](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1448)

  Source: [SDL_audio.h:1587](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1587) · [LMX adapter: audio.lm2:59330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59330) · [SDL_audio.h:1615](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1615) · [LMX adapter: audio.lm2:59330](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59330)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_58e07de233ff1fca).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamData](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59481)

  Query an audio stream for its currently-bound device.

  **Result:** the bound audio device, or 0 if not bound or invalid.

  **Call shape [`SDL_GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59481):**

  ```lm2
  audio\sdl\GetAudioStreamDevice(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This reports the logical audio device that an audio stream is currently
  bound to.

  If not bound, or invalid, this returns zero, which is not a valid device
  ID.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BindAudioStream
  sa: SDL_BindAudioStreams

  </details>

  **C implementation:** [SDL_audio.c:2222](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2222)

  Source: [SDL_audio.h:1036](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1036) · [LMX adapter: audio.lm2:59474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59474) · [SDL_audio.h:1055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1055) · [LMX adapter: audio.lm2:59474](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59474)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_e183c822a29811f5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamDevice](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59325)

  Query the current format of an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59325):**

  ```lm2
  audio\sdl\GetAudioStreamFormat(input_stream input_src_spec input_dst_spec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamFormat

  </details>

  **C implementation:** [SDL_audiocvt.c:536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-536)

  Source: [SDL_audio.h:1113](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1113) · [LMX adapter: audio.lm2:59315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59315) · [SDL_audio.h:1129](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1129) · [LMX adapter: audio.lm2:59315](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59315)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5ca5c1e90ba1cd7b).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamFormat](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59503)

  Get the frequency ratio of an audio stream.

  **Result:** the frequency ratio of the stream or 0.0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59503):**

  ```lm2
  audio\sdl\GetAudioStreamFrequencyRatio(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamFrequencyRatio

  </details>

  **C implementation:** [SDL_audiocvt.c:718](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-718)

  Source: [SDL_audio.h:1171](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1171) · [LMX adapter: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59496) · [SDL_audio.h:1185](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1185) · [LMX adapter: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59496)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_807695be9d01fa84).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamFrequencyRatio](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamFrequencyRatio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59510)

  Get the gain of an audio stream.

  **Result:** the gain of the stream or -1.0f on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59510):**

  ```lm2
  audio\sdl\GetAudioStreamGain(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The gain of a stream is its volume; a larger gain means a louder output,
  with a gain of zero being silence.

  Audio streams default to a gain of 1.0f (no change in output).

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamGain

  </details>

  **C implementation:** [SDL_audiocvt.c:755](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-755)

  Source: [SDL_audio.h:1215](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1215) · [LMX adapter: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59496) · [SDL_audio.h:1234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1234) · [LMX adapter: audio.lm2:59496](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59496)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d3bbbe9411aab167).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamGain](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamGain) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59371)

  Get the current input channel map of an audio stream.

  **Result:** an array of the current channel mapping, with as many elements as
  the current output spec's channels, or NULL if default. This
  should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59371):**

  ```lm2
  audio\sdl\GetAudioStreamInputChannelMap(input_stream input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Channel maps are optional; most things do not need them, instead passing
  data in the [order that SDL expects](CategoryAudio#channel-layouts).

  Audio streams default to no remapping applied. This is represented by
  returning NULL, and does not signify an error.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **C implementation:** [SDL_audiocvt.c:682](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-682)

  Source: [SDL_audio.h:1261](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1261) · [LMX adapter: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59361) · [SDL_audio.h:1283](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1283) · [LMX adapter: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_09297695f2f177ac).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamInputChannelMap](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamInputChannelMap) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59380)

  Get the current output channel map of an audio stream.

  **Result:** an array of the current channel mapping, with as many elements as
  the current output spec's channels, or NULL if default. This
  should be freed with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59380):**

  ```lm2
  audio\sdl\GetAudioStreamOutputChannelMap(input_stream input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Channel maps are optional; most things do not need them, instead passing
  data in the [order that SDL expects](CategoryAudio#channel-layouts).

  Audio streams default to no remapping applied. This is represented by
  returning NULL, and does not signify an error.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **C implementation:** [SDL_audiocvt.c:700](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-700)

  Source: [SDL_audio.h:1285](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1285) · [LMX adapter: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59361) · [SDL_audio.h:1307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1307) · [LMX adapter: audio.lm2:59361](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59361)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c0c27353e1612cc9).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamOutputChannelMap](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamOutputChannelMap) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L59492)

  Get the properties associated with an audio stream.

  **Result:** a valid property ID on success or 0 on failure; call
  SDL_GetError() for more information.

  **Call shape [`SDL_GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L59492):**

  ```lm2
  audio\sdl\GetAudioStreamProperties(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The application can hang any data it wants here, but the following
  properties are understood by SDL:

  - `SDL_PROP_AUDIOSTREAM_AUTO_CLEANUP_BOOLEAN`: if true (the default), the
  stream be automatically cleaned up when the audio subsystem quits. If set
  to false, the streams will persist beyond that. This property is ignored
  for streams created through SDL_OpenAudioDeviceStream(), and will always
  be cleaned up. Streams that are not cleaned up will still be unbound from
  devices when the audio subsystem quits. This property was added in SDL
  3.4.0.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_audiocvt.c:475](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-475)

  Source: [SDL_audio.h:1086](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1086) · [LMX adapter: audio.lm2:59485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59485) · [SDL_audio.h:1108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1108) · [LMX adapter: audio.lm2:59485](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59485)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0d9e615170b0fbcc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamProperties](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamProperties) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L59529)

  Get the number of bytes currently queued.

  **Result:** the number of bytes queued or -1 on failure; call SDL_GetError()
  for more information.

  **Call shape [`SDL_GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L59529):**

  ```lm2
  audio\sdl\GetAudioStreamQueued(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the number of bytes put into a stream as input, not the number that
  can be retrieved as output. Because of several details, it's not possible
  to calculate one number directly from the other. If you need to know how
  much usable data can be retrieved right now, you should use
  SDL_GetAudioStreamAvailable() and not this function.

  Note that audio streams can change their input format at any time, even if
  there is still data queued in a different format, so the returned byte
  count will not necessarily match the number of _sample frames_ available.
  Users of this API should be aware of format changes they make when feeding
  a stream and plan accordingly.

  Queued data is not converted until it is consumed by
  SDL_GetAudioStreamData, so this value should be representative of the exact
  data that was put into the stream.

  If the stream has so much data that it would overflow an int, the return
  value is clamped to a maximum value, but no queued data is lost; if there
  are gigabytes of data queued, the app might need to read some of it with
  SDL_GetAudioStreamData before this function's return value is no longer
  clamped.

  number of sample frames that are currently queued as input.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PutAudioStreamData
  sa: SDL_ClearAudioStream

  </details>

  **C implementation:** [SDL_audiocvt.c:1480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1480)

  Source: [SDL_audiocvt.c:1479](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1479) · [SDL_audio.h:1644](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1644) · [LMX adapter: audio.lm2:59514](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59514)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b65b45676068d07c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioStreamQueued](https://wiki.libsdl.org/SDL3/SDL_GetAudioStreamQueued) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59562)

  Lock an audio stream for serialized access.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59562):**

  ```lm2
  audio\sdl\LockAudioStream(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Each SDL_AudioStream has an internal mutex it uses to protect its data
  structures from threading conflicts. This function allows an app to lock
  that mutex, which could be useful if registering callbacks on this stream.

  One does not need to lock a stream to use in it most cases, as the stream
  manages this lock internally. However, this lock is held during callbacks,
  which may run from arbitrary threads at any time, so if an app needs to
  protect shared data during those callbacks, locking the stream guarantees
  that the callback is not running while the lock is held.

  As this is just a wrapper over SDL_LockMutex for an internal lock; it has
  all the same attributes (recursive locks are allowed, etc).

  Note that when the stream's callback runs, SDL is holding both an internal
  mutex for the audio device and the stream's lock, in that order. Which is
  to say: while this function can protect arbitrary data, calling into some
  SDL audio functions while holding this lock may cause a deadlock--the app
  holds this lock, and then calls into something that wants to obtain the
  device lock, in the opposite order that SDL's audio thread obtained them.
  Therefore, best practice is to use this function to protect simple app data
  against the audio callback, and be careful about what SDL functions one
  calls while locked outside of the callback.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_UnlockAudioStream

  </details>

  **C implementation:** [SDL_audiocvt.c:516](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-516)

  Source: [SDL_audio.h:1791](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1791) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533) · [SDL_audio.h:1827](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1827) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_10365e8cb5058134).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_LockAudioStream](https://wiki.libsdl.org/SDL3/SDL_LockAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L59105)

  Open a specific audio device.

  **Result:** the device ID on success or 0 on failure; call SDL_GetError() for
  more information.

  **Call shape [`SDL_OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L59105):**

  ```lm2
  audio\sdl\OpenAudioDevice(input_devid input_spec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  You can open both playback and recording devices through this function.
  Playback devices will take data from bound audio streams, mix it, and send
  it to the hardware. Recording devices will feed any bound audio streams
  with a copy of any incoming data.

  An opened audio device starts out with no audio streams bound. To start
  audio playing, bind a stream and supply audio data to it. Unlike SDL2,
  there is no audio callback; you only bind audio streams and make sure they
  have data flowing into them (however, you can simulate SDL2's semantics
  fairly closely by using SDL_OpenAudioDeviceStream instead of this
  function).

  If you don't care about opening a specific device, pass a `devid` of either
  `SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK` or
  `SDL_AUDIO_DEVICE_DEFAULT_RECORDING`. In this case, SDL will try to pick
  the most reasonable default, and may also switch between physical devices
  seamlessly later, if the most reasonable default changes during the
  lifetime of this opened device (user changed the default in the OS's system
  preferences, the default got unplugged so the system jumped to a new
  default, the user plugged in headphones on a mobile device, etc). Unless
  you have a good reason to choose a specific device, this is probably what
  you want.

  You may request a specific format for the audio device, but there is no
  promise the device will honor that request for several reasons. As such,
  it's only meant to be a hint as to what data your app will provide. Audio
  streams will accept data in whatever format you specify and manage
  conversion for you as appropriate. SDL_GetAudioDeviceFormat can tell you
  the preferred format for the device before opening and the actual format
  the device is using after opening.

  It's legal to open the same device ID more than once; each successful open
  will generate a new logical SDL_AudioDeviceID that is managed separately
  from others on the same physical device. This allows libraries to open a
  device separately from the main app and bind its own streams without
  conflicting.

  It is also legal to open a device ID returned by a previous call to this
  function; doing so just creates another logical device on the same physical
  device. This may be useful for making logical groupings of audio streams.

  This function returns the opened device ID on success. This is a new,
  unique SDL_AudioDeviceID that represents a logical device.

  Some backends might offer arbitrary devices (for example, a networked audio
  protocol that can connect to an arbitrary server). For these, as a change
  from SDL2, you should open a default device ID and use an SDL hint to
  specify the target if you care, or otherwise let the backend figure out a
  reasonable default. Most backends don't offer anything like this, and often
  this would be an end user setting an environment variable for their custom
  need, and not something an application should specifically manage.

  When done with an audio device, possibly at the end of the app's life, one
  should call SDL_CloseAudioDevice() on the returned device id.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_CloseAudioDevice
  sa: SDL_GetAudioDeviceFormat

  </details>

  **C implementation:** [SDL_audio.c:1894](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1894)

  Source: [SDL_audio.h:663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-663) · [LMX adapter: audio.lm2:59095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59095) · [SDL_audio.h:737](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-737) · [LMX adapter: audio.lm2:59095](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59095)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_6e1df58e12d81f1d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_OpenAudioDevice](https://wiki.libsdl.org/SDL3/SDL_OpenAudioDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L59127)

  Convenience function for straightforward audio init for the common case.

  **Result:** an audio stream on success, ready to use, or NULL on failure; call
  SDL_GetError() for more information. When done with this stream,
  call SDL_DestroyAudioStream to free resources and close the
  device.

  **Call shape [`SDL_OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L59127):**

  ```lm2
  audio\sdl\OpenAudioDeviceStream(input_devid input_spec input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  If all your app intends to do is provide a single source of PCM audio, this
  function allows you to do all your audio setup in a single call.

  This is also intended to be a clean means to migrate apps from SDL2.

  This function will open an audio device, create a stream and bind it.
  Unlike other methods of setup, the audio device will be closed when this
  stream is destroyed, so the app can treat the returned SDL_AudioStream as
  the only object needed to manage audio playback.

  Also unlike other functions, the audio device begins paused. This is to map
  more closely to SDL2-style behavior, since there is no extra step here to
  bind a stream to begin audio flowing. The audio device should be resumed
  with SDL_ResumeAudioStreamDevice().

  This function works with both playback and recording devices.

  The `spec` parameter represents the app's side of the audio stream. That
  is, for recording audio, this will be the output format, and for playing
  audio, this will be the input format. If spec is NULL, the system will
  choose the format, and the app can use SDL_GetAudioStreamFormat() to obtain
  this information later.

  If you don't care about opening a specific audio device, you can (and
  probably _should_), use SDL_AUDIO_DEVICE_DEFAULT_PLAYBACK for playback and
  SDL_AUDIO_DEVICE_DEFAULT_RECORDING for recording.

  One can optionally provide a callback function; if NULL, the app is
  expected to queue audio data for playback (or unqueue audio data if
  capturing). Otherwise, the callback will begin to fire once the device is
  unpaused.

  Destroying the returned stream with SDL_DestroyAudioStream will also close
  the audio device associated with this stream.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioStreamDevice
  sa: SDL_ResumeAudioStreamDevice

  </details>

  **C implementation:** [SDL_audio.c:2242](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2242)

  Source: [SDL_audio.h:2010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2010) · [LMX adapter: audio.lm2:59110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59110) · [SDL_audio.h:2070](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-2070) · [LMX adapter: audio.lm2:59110](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59110)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_030a1c1c74dc9547).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_OpenAudioDeviceStream](https://wiki.libsdl.org/SDL3/SDL_OpenAudioDeviceStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58830)

  Use this function to pause audio playback on a specified device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58830):**

  ```lm2
  audio\sdl\PauseAudioDevice(input_devid)
  ```

  <a id="worked-capi_069709219ee901c5"></a>
  **LMX example · `SDL_PauseAudioDevice`**

  Pause playback using the identifier of an open logical SDL device.

  ```lm2
  PausePlayback:
      audio\sdl\SDL_AudioDeviceID: device
      return: native_bool
      run:
          return: audio\sdl\PauseAudioDevice(device)
  ```

  True means playback is paused. Pass the same identifier to SDL_ResumeAudioDevice to resume.

  <details>
  <summary>Details from the library documentation</summary>

  This function pauses audio processing for a given device. Any bound audio
  streams will not progress, and no audio will be generated. Pausing one
  device does not prevent other unpaused devices from running.

  Unlike in SDL2, audio devices start in an _unpaused_ state, since an app
  has to bind a stream before any audio will flow. Pausing a paused device is
  a legal no-op.

  Pausing a device can be useful to halt all audio without unbinding all the
  audio streams. This might be useful while a game is paused, or a level is
  loading, etc.

  Physical devices can not be paused or unpaused, only logical devices
  created through SDL_OpenAudioDevice() can be.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ResumeAudioDevice
  sa: SDL_AudioDevicePaused

  </details>

  **C implementation:** [SDL_audio.c:1976](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1976)

  Source: [SDL_audio.h:778](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-778) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802) · [SDL_audio.h:807](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-807) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_069709219ee901c5).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_PauseAudioDevice](https://wiki.libsdl.org/SDL3/SDL_PauseAudioDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59569)

  Use this function to pause audio playback on the audio device associated with an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59569):**

  ```lm2
  audio\sdl\PauseAudioStreamDevice(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function pauses audio processing for a given device. Any bound audio
  streams will not progress, and no audio will be generated. Pausing one
  device does not prevent other unpaused devices from running.

  Pausing a device can be useful to halt all audio without unbinding all the
  audio streams. This might be useful while a game is paused, or a level is
  loading, etc.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ResumeAudioStreamDevice

  </details>

  **C implementation:** [SDL_audio.c:2309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2309)

  Source: [SDL_audio.h:1724](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1724) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533) · [SDL_audio.h:1746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1746) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_9f3b025eea5fc3cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_PauseAudioStreamDevice](https://wiki.libsdl.org/SDL3/SDL_PauseAudioStreamDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59250)

  Add data to the stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L59250):**

  ```lm2
  audio\sdl\PutAudioStreamData(input_stream input_buf input_len)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This data must match the format/channels/samplerate specified in the latest
  call to SDL_SetAudioStreamFormat, or the format specified when creating the
  stream if it hasn't been changed.

  Note that this call simply copies the unconverted data for later. This is
  different than SDL2, where data was converted during the Put call and the
  Get call would just dequeue the previously-converted data.

  threadsafety: It is safe to call this function from any thread, but if the
  stream has a callback set, the caller might need to manage
  extra locking.

  since: This function is available since SDL 3.2.0.

  sa: SDL_ClearAudioStream
  sa: SDL_FlushAudioStream
  sa: SDL_GetAudioStreamData
  sa: SDL_GetAudioStreamQueued

  </details>

  **C implementation:** [SDL_audiocvt.c:858](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-858)

  Source: [SDL_audio.h:1427](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1427) · [LMX adapter: audio.lm2:59239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59239) · [SDL_audio.h:1455](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1455) · [LMX adapter: audio.lm2:59239](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59239)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_53bee0a5822b990c).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_PutAudioStreamData](https://wiki.libsdl.org/SDL3/SDL_PutAudioStreamData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L59271)

  Add external data to an audio stream without copying it.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L59271):**

  ```lm2
  audio\sdl\PutAudioStreamDataNoCopy(input_stream input_buf input_len input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Unlike SDL_PutAudioStreamData(), this function does not make a copy of the
  provided data, instead storing the provided pointer. This means that the
  put operation does not need to allocate and copy the data, but the original
  data must remain available until the stream is done with it, either by
  being read from the stream in its entirety, or a call to
  SDL_ClearAudioStream() or SDL_DestroyAudioStream().

  The data must match the format/channels/samplerate specified in the latest
  call to SDL_SetAudioStreamFormat, or the format specified when creating the
  stream if it hasn't been changed.

  An optional callback may be provided, which is called when the stream no
  longer needs the data. Once this callback fires, the stream will not access
  the data again. This callback will fire for any reason the data is no
  longer needed, including clearing or destroying the stream.

  Note that there is still an allocation to store tracking information, so
  this function is more efficient for larger blocks of data. If you're
  planning to put a few samples at a time, it will be more efficient to use
  SDL_PutAudioStreamData(), which allocates and buffers in blocks.

  threadsafety: It is safe to call this function from any thread, but if the
  stream has a callback set, the caller might need to manage
  extra locking.

  since: This function is available since SDL 3.4.0.

  sa: SDL_ClearAudioStream
  sa: SDL_FlushAudioStream
  sa: SDL_GetAudioStreamData
  sa: SDL_GetAudioStreamQueued

  </details>

  **C implementation:** [SDL_audiocvt.c:1058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-1058)

  Source: [SDL_audio.h:1487](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1487) · [LMX adapter: audio.lm2:59255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59255) · [SDL_audio.h:1532](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1532) · [LMX adapter: audio.lm2:59255](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59255)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_248dfb6c9b07dace).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_PutAudioStreamDataNoCopy](https://wiki.libsdl.org/SDL3/SDL_PutAudioStreamDataNoCopy) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L59234)

  Add data to the stream with each channel in a separate array.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L59234):**

  ```lm2
  audio\sdl\PutAudioStreamPlanarData(input_stream input_channel_buffers input_num_channels input_num_samples)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This data must match the format/channels/samplerate specified in the latest
  call to SDL_SetAudioStreamFormat, or the format specified when creating the
  stream if it hasn't been changed.

  The data will be interleaved and queued. Note that SDL_AudioStream only
  operates on interleaved data, so this is simply a convenience function for
  easily queueing data from sources that provide separate arrays. There is no
  equivalent function to retrieve planar data.

  The arrays in `channel_buffers` are ordered as they are to be interleaved;
  the first array will be the first sample in the interleaved data. Any
  individual array may be NULL; in this case, silence will be interleaved for
  that channel.

  `num_channels` specifies how many arrays are in `channel_buffers`. This can
  be used as a safety to prevent overflow, in case the stream format has
  changed elsewhere. If more channels are specified than the current input
  spec, they are ignored. If less channels are specified, the missing arrays
  are treated as if they are NULL (silence is written to those channels). If
  the count is -1, SDL will assume the array count matches the current input
  spec.

  Note that `num_samples` is the number of _samples per array_. This can also
  be thought of as the number of _sample frames_ to be queued. A value of 1
  with stereo arrays will queue two samples to the stream. This is different
  than SDL_PutAudioStreamData, which wants the size of a single array in
  bytes.

  threadsafety: It is safe to call this function from any thread, but if the
  stream has a callback set, the caller might need to manage
  extra locking.

  since: This function is available since SDL 3.4.0.

  sa: SDL_ClearAudioStream
  sa: SDL_FlushAudioStream
  sa: SDL_GetAudioStreamData
  sa: SDL_GetAudioStreamQueued

  </details>

  **C implementation:** [SDL_audiocvt.c:980](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-980)

  Source: [SDL_audio.h:1534](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1534) · [LMX adapter: audio.lm2:59222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59222) · [SDL_audio.h:1585](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1585) · [LMX adapter: audio.lm2:59222](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59222)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf3734dde1dcac4f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_PutAudioStreamPlanarData](https://wiki.libsdl.org/SDL3/SDL_PutAudioStreamPlanarData) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58837)

  Use this function to unpause audio playback on a specified device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L58837):**

  ```lm2
  audio\sdl\ResumeAudioDevice(input_devid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function unpauses audio processing for a given device that has
  previously been paused with SDL_PauseAudioDevice(). Once unpaused, any
  bound audio streams will begin to progress again, and audio can be
  generated.

  Unlike in SDL2, audio devices start in an _unpaused_ state, since an app
  has to bind a stream before any audio will flow. Unpausing an unpaused
  device is a legal no-op.

  Physical devices can not be paused or unpaused, only logical devices
  created through SDL_OpenAudioDevice() can be.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_AudioDevicePaused
  sa: SDL_PauseAudioDevice

  </details>

  **C implementation:** [SDL_audio.c:1981](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1981)

  Source: [SDL_audio.h:809](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-809) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802) · [SDL_audio.h:835](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-835) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_1f905cf48d0568fa).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_ResumeAudioDevice](https://wiki.libsdl.org/SDL3/SDL_ResumeAudioDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59576)

  Use this function to unpause audio playback on the audio device associated with an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L59576):**

  ```lm2
  audio\sdl\ResumeAudioStreamDevice(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function unpauses audio processing for a given device that has
  previously been paused. Once unpaused, any bound audio streams will begin
  to progress again, and audio can be generated.

  SDL_OpenAudioDeviceStream opens audio devices in a paused state, so this
  function call is required for audio playback to begin on such devices.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_PauseAudioStreamDevice

  </details>

  **C implementation:** [SDL_audio.c:2319](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2319)

  Source: [SDL_audio.h:1748](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1748) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533) · [SDL_audio.h:1769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1769) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5f55ccfe80d77aa4).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_ResumeAudioStreamDevice](https://wiki.libsdl.org/SDL3/SDL_ResumeAudioStreamDevice) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L59044)

  Change the gain of an audio device.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L59044):**

  ```lm2
  audio\sdl\SetAudioDeviceGain(input_devid input_gain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The gain of a device is its volume; a larger gain means a louder output,
  with a gain of zero being silence.

  Audio devices default to a gain of 1.0f (no change in output).

  Physical devices may not have their gain changed, only logical devices, and
  this function will always return false when used on physical devices. While
  it might seem attractive to adjust several logical devices at once in this
  way, it would allow an app or library to interfere with another portion of
  the program's otherwise-isolated devices.

  This is applied, along with any per-audiostream gain, during playback to
  the hardware, and can be continuously changed to create various effects. On
  recording devices, this will adjust the gain before passing the data into
  an audiostream; that recording audiostream can then adjust its gain further
  when outputting the data elsewhere, if it likes, but that second gain is
  not applied until the data leaves the audiostream again.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioDeviceGain

  </details>

  **C implementation:** [SDL_audio.c:2007](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2007)

  Source: [SDL_audio.h:882](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-882) · [LMX adapter: audio.lm2:59035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59035) · [SDL_audio.h:915](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-915) · [LMX adapter: audio.lm2:59035](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59035)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_0482e99e3ca0fdfd).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioDeviceGain](https://wiki.libsdl.org/SDL3/SDL_SetAudioDeviceGain) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59356)

  Change the input and output formats of an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L59356):**

  ```lm2
  audio\sdl\SetAudioStreamFormat(input_stream input_src_spec input_dst_spec)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Future calls to and SDL_GetAudioStreamAvailable and SDL_GetAudioStreamData
  will reflect the new format, and future calls to SDL_PutAudioStreamData
  must provide data in the new input formats.

  Data that was previously queued in the stream will still be operated on in
  the format that was current when it was added, which is to say you can put
  the end of a sound file in one format to a stream, change formats for the
  next sound file, and start putting that new data while the previous sound
  file is still queued, and everything will still play back correctly.

  If a stream is bound to a device, then the format of the side of the stream
  bound to a device cannot be changed (src_spec for recording devices,
  dst_spec for playback devices). Attempts to make a change to this side will
  be ignored, but this will not report an error. The other side's format can
  be changed.

  `src_spec` and `dst_spec` may each be NULL; a NULL spec signals not to
  change the current format for that side of the stream.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioStreamFormat
  sa: SDL_SetAudioStreamFrequencyRatio

  </details>

  **C implementation:** [SDL_audiocvt.c:566](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-566)

  Source: [SDL_audio.h:1131](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1131) · [LMX adapter: audio.lm2:59346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59346) · [SDL_audio.h:1169](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1169) · [LMX adapter: audio.lm2:59346](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59346)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c557647347f1f774).

  **Further reading:** [DevDocs: Formatted output (related C reference)](https://devdocs.io/c/io/fprintf) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioStreamFormat](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamFormat) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59298)

  Change the frequency ratio of an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L59298):**

  ```lm2
  audio\sdl\SetAudioStreamFrequencyRatio(input_stream input_ratio)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The frequency ratio is used to adjust the rate at which input data is
  consumed. Changing this effectively modifies the speed and pitch of the
  audio. A value greater than 1.0f will play the audio faster, and at a
  higher pitch. A value less than 1.0f will play the audio slower, and at a
  lower pitch. 1.0f means play at normal speed.

  This is applied during SDL_GetAudioStreamData, and can be continuously
  changed to create various effects.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioStreamFrequencyRatio
  sa: SDL_SetAudioStreamFormat

  </details>

  **C implementation:** [SDL_audiocvt.c:732](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-732)

  Source: [SDL_audio.h:1187](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1187) · [LMX adapter: audio.lm2:59289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59289) · [SDL_audio.h:1213](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1213) · [LMX adapter: audio.lm2:59289](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59289)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_ab065bda74c7396a).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioStreamFrequencyRatio](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamFrequencyRatio) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59285)

  Change the gain of an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L59285):**

  ```lm2
  audio\sdl\SetAudioStreamGain(input_stream input_gain)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The gain of a stream is its volume; a larger gain means a louder output,
  with a gain of zero being silence.

  Audio streams default to a gain of 1.0f (no change in output).

  This is applied during SDL_GetAudioStreamData, and can be continuously
  changed to create various effects.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioStreamGain

  </details>

  **C implementation:** [SDL_audiocvt.c:769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-769)

  Source: [SDL_audio.h:1236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1236) · [LMX adapter: audio.lm2:59276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59276) · [SDL_audio.h:1259](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1259) · [LMX adapter: audio.lm2:59276](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59276)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_3106aed11eff7c6f).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioStreamGain](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamGain) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L59182)

  Set a callback that runs when data is requested from an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information. This only fails if `stream` is NULL.

  **Call shape [`SDL_SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L59182):**

  ```lm2
  audio\sdl\SetAudioStreamGetCallback(input_stream input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This callback is called _before_ data is obtained from the stream, giving
  the callback the chance to add more on-demand.

  The callback can (optionally) call SDL_PutAudioStreamData() to add more
  audio to the stream during this call; if needed, the request that triggered
  this callback will obtain the new data immediately.

  The callback's `additional_amount` argument is roughly how many bytes of
  _unconverted_ data (in the stream's input format) is needed by the caller,
  although this may overestimate a little for safety. This takes into account
  how much is already in the stream and only asks for any extra necessary to
  resolve the request, which means the callback may be asked for zero bytes,
  and a different amount on each call.

  The callback is not required to supply exact amounts; it is allowed to
  supply too much or too little or none at all. The caller will get what's
  available, up to the amount they requested, regardless of this callback's
  outcome.

  Clearing or flushing an audio stream does not call this callback.

  This function obtains the stream's lock, which means any existing callback
  (get or put) in progress will finish running before setting the new
  callback.

  Setting a NULL function turns off the callback.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamPutCallback

  </details>

  **C implementation:** [SDL_audiocvt.c:490](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-490)

  Source: [SDL_audio.h:1892](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1892) · [LMX adapter: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59170) · [SDL_audio.h:1936](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1936) · [LMX adapter: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59170)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_2aacd38e8765af62).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioStreamGetCallback](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamGetCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59208)

  Set the current input channel map of an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59208):**

  ```lm2
  audio\sdl\SetAudioStreamInputChannelMap(input_stream input_chmap input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Channel maps are optional; most things do not need them, instead passing
  data in the [order that SDL expects](CategoryAudio#channel-layouts).

  The input channel map reorders data that is added to a stream via
  SDL_PutAudioStreamData. Future calls to SDL_PutAudioStreamData must provide
  data in the new channel order.

  Each item in the array represents an input channel, and its value is the
  channel that it should be remapped to. To reverse a stereo signal's left
  and right values, you'd have an array of `{ 1, 0 }`. It is legal to remap
  multiple channels to the same thing, so `{ 1, 1 }` would duplicate the
  right channel to both channels of a stereo signal. An element in the
  channel map set to -1 instead of a valid channel will mute that channel,
  setting it to a silence value.

  You cannot change the number of channels through a channel map, just
  reorder/mute them.

  Data that was previously queued in the stream will still be operated on in
  the order that was current when it was added, which is to say you can put
  the end of a sound file in one order to a stream, change orders for the
  next sound file, and start putting that new data while the previous sound
  file is still queued, and everything will still play back correctly.

  Audio streams default to no remapping applied. Passing a NULL channel map
  is legal, and turns off remapping.

  SDL will copy the channel map; the caller does not have to save this array
  after this call.

  If `count` is not equal to the current number of channels in the audio
  stream's format, this will fail. This is a safety measure to make sure a
  race condition hasn't changed the format while this call is setting the
  channel map.

  Unlike attempting to change the stream's format, the input channel map on a
  stream bound to a recording device is permitted to change at any time; any
  data added to the stream from the device after this call will have the new
  mapping, but previously-added data will still have the prior mapping.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running. Don't change the
  stream's format to have a different number of channels from a
  different thread at the same time, though!

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamOutputChannelMap

  </details>

  **C implementation:** [SDL_audiocvt.c:672](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-672)

  Source: [SDL_audio.h:1309](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1309) · [LMX adapter: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59197) · [SDL_audio.h:1367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1367) · [LMX adapter: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_c4e263c1ff0f975d).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioStreamInputChannelMap](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamInputChannelMap) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59217)

  Set the current output channel map of an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L59217):**

  ```lm2
  audio\sdl\SetAudioStreamOutputChannelMap(input_stream input_chmap input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Channel maps are optional; most things do not need them, instead passing
  data in the [order that SDL expects](CategoryAudio#channel-layouts).

  The output channel map reorders data that is leaving a stream via
  SDL_GetAudioStreamData.

  Each item in the array represents an input channel, and its value is the
  channel that it should be remapped to. To reverse a stereo signal's left
  and right values, you'd have an array of `{ 1, 0 }`. It is legal to remap
  multiple channels to the same thing, so `{ 1, 1 }` would duplicate the
  right channel to both channels of a stereo signal. An element in the
  channel map set to -1 instead of a valid channel will mute that channel,
  setting it to a silence value.

  You cannot change the number of channels through a channel map, just
  reorder/mute them.

  The output channel map can be changed at any time, as output remapping is
  applied during SDL_GetAudioStreamData.

  Audio streams default to no remapping applied. Passing a NULL channel map
  is legal, and turns off remapping.

  SDL will copy the channel map; the caller does not have to save this array
  after this call.

  If `count` is not equal to the current number of channels in the audio
  stream's format, this will fail. This is a safety measure to make sure a
  race condition hasn't changed the format while this call is setting the
  channel map.

  Unlike attempting to change the stream's format, the output channel map on
  a stream bound to a recording device is permitted to change at any time;
  any data added to the stream after this call will have the new mapping, but
  previously-added data will still have the prior mapping. When the channel
  map doesn't match the hardware's channel layout, SDL will convert the data
  before feeding it to the device for playback.

  threadsafety: It is safe to call this function from any thread, as it holds
  a stream-specific mutex while running. Don't change the
  stream's format to have a different number of channels from a
  a different thread at the same time, though!

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamInputChannelMap

  </details>

  **C implementation:** [SDL_audiocvt.c:677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-677)

  Source: [SDL_audio.h:1369](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1369) · [LMX adapter: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59197) · [SDL_audio.h:1425](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1425) · [LMX adapter: audio.lm2:59197](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59197)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_59f41c6aaa72e909).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioStreamOutputChannelMap](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamOutputChannelMap) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L59192)

  Set a callback that runs when data is added to an audio stream.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information. This only fails if `stream` is NULL.

  **Call shape [`SDL_SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L59192):**

  ```lm2
  audio\sdl\SetAudioStreamPutCallback(input_stream input_callback input_userdata)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This callback is called _after_ the data is added to the stream, giving the
  callback the chance to obtain it immediately.

  The callback can (optionally) call SDL_GetAudioStreamData() to obtain audio
  from the stream during this call.

  The callback's `additional_amount` argument is how many bytes of
  _converted_ data (in the stream's output format) was provided by the
  caller, although this may underestimate a little for safety. This value
  might be less than what is currently available in the stream, if data was
  already there, and might be less than the caller provided if the stream
  needs to keep a buffer to aid in resampling. Which means the callback may
  be provided with zero bytes, and a different amount on each call.

  The callback may call SDL_GetAudioStreamAvailable to see the total amount
  currently available to read from the stream, instead of the total provided
  by the current call.

  The callback is not required to obtain all data. It is allowed to read less
  or none at all. Anything not read now simply remains in the stream for
  later access.

  Clearing or flushing an audio stream does not call this callback.

  This function obtains the stream's lock, which means any existing callback
  (get or put) in progress will finish running before setting the new
  callback.

  Setting a NULL function turns off the callback.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_SetAudioStreamGetCallback

  </details>

  **C implementation:** [SDL_audiocvt.c:503](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-503)

  Source: [SDL_audio.h:1938](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1938) · [LMX adapter: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59170) · [SDL_audio.h:1985](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1985) · [LMX adapter: audio.lm2:59170](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59170)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_4d7d37dc7545ff50).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_SetAudioStreamPutCallback](https://wiki.libsdl.org/SDL3/SDL_SetAudioStreamPutCallback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59598)

  Unbind a single audio stream from its audio device.

  **Call shape [`SDL_UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59598):**

  ```lm2
  audio\sdl\UnbindAudioStream(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a convenience function, equivalent to calling
  `SDL_UnbindAudioStreams(&stream, 1)`.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BindAudioStream

  </details>

  **C implementation:** [SDL_audio.c:2217](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2217)

  Source: [SDL_audio.h:1020](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1020) · [LMX adapter: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59587) · [SDL_audio.h:1034](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1034) · [LMX adapter: audio.lm2:59587](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59587)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_00bc02382f02ca02).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_UnbindAudioStream](https://wiki.libsdl.org/SDL3/SDL_UnbindAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59310)

  Unbind a list of audio streams from their audio devices.

  **Call shape [`SDL_UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L59310):**

  ```lm2
  audio\sdl\UnbindAudioStreams(input_streams input_num_streams)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The streams being unbound do not all have to be on the same device. All
  streams on the same device will be unbound atomically (data will stop
  flowing through all unbound streams on the same device at the same time).

  Unbinding a stream that isn't bound to a device is a legal no-op.

  !!! FIXME: this and BindAudioStreams are mutex nightmares.  :/

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_BindAudioStreams

  </details>

  **C implementation:** [SDL_audio.c:2146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2146)

  Source: [SDL_audio.c:2145](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-2145) · [SDL_audio.h:999](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-999) · [LMX adapter: audio.lm2:59303](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59303)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_5fc10651f364f9d8).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_UnbindAudioStreams](https://wiki.libsdl.org/SDL3/SDL_UnbindAudioStreams) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59583)

  Unlock an audio stream for serialized access.

  **Result:** true on success or false on failure; call SDL_GetError() for more
  information.

  **Call shape [`SDL_UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L59583):**

  ```lm2
  audio\sdl\UnlockAudioStream(input_stream)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This unlocks an audio stream after a call to SDL_LockAudioStream.

  threadsafety: You should only call this from the same thread that
  previously called SDL_LockAudioStream.

  since: This function is available since SDL 3.2.0.

  sa: SDL_LockAudioStream

  </details>

  **C implementation:** [SDL_audiocvt.c:526](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audiocvt.c&lang=en#line-526)

  Source: [SDL_audio.h:1830](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1830) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533) · [SDL_audio.h:1846](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-1846) · [LMX adapter: audio.lm2:59533](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59533)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_7498fb40e7480943).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_UnlockAudioStream](https://wiki.libsdl.org/SDL3/SDL_UnlockAudioStream) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41255)

  Initializes a device config with default settings.

  **Upstream usage excerpt:**

  ```c
  if (ma_encoder_init_file(argv[1], &encoderConfig, &encoder) != MA_SUCCESS) {
      printf("Failed to initialize output file.\n");
      return -1;
  }

  deviceConfig = ma_device_config_init(ma_device_type_capture);
  deviceConfig.capture.format   = encoder.config.format;
  deviceConfig.capture.channels = encoder.config.channels;
  deviceConfig.sampleRate       = encoder.config.sampleRate;
  deviceConfig.dataCallback     = data_callback;
  deviceConfig.pUserData        = &encoder;

  result = ma_device_init(NULL, &deviceConfig, &device);
  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L41255):**

  ```lm2
  audio\miniaudio\ma_device_config_init(input_deviceType)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  deviceType (in)
  The type of the device this config is being initialized for. This must set to one of the following:

  |-------------------------|
  | Device Type             |
  |-------------------------|
  | ma_device_type_playback |
  | ma_device_type_capture  |
  | ma_device_type_duplex   |
  | ma_device_type_loopback |
  |-------------------------|

  Return Value
  ------------
  A new device config object with default settings. You will typically want to adjust the config after this function returns. See remarks.

  Thread Safety
  -------------
  Safe.

  Callback Safety
  ---------------
  Safe, but don't try initializing a device in a callback.

  Remarks
  -------
  The returned config will be initialized to defaults. You will normally want to customize a few variables before initializing the device. See Example 1 for a
  typical configuration which sets the sample format, channel count, sample rate, data callback and user data. These are usually things you will want to change
  before initializing the device.

  See `ma_device_init()` for details on specific configuration options.

  Example 1 - Simple Configuration
  --------------------------------
  The example below is what a program will typically want to configure for each device at a minimum. Notice how `ma_device_config_init()` is called first, and
  then the returned object is modified directly. This is important because it ensures that your program continues to work as new configuration options are added
  to the `ma_device_config` structure.

  ```c
  ma_device_config config = ma_device_config_init(ma_device_type_playback);
  config.playback.format   = ma_format_f32;
  config.playback.channels = 2;
  config.sampleRate        = 48000;
  config.dataCallback      = ma_data_callback;
  config.pUserData         = pMyUserData;
  ```

  See Also
  --------
  ma_device_init()
  ma_device_init_ex()

  </details>

  **Implementation in header:** [miniaudio.h:43782](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43782) · [LMX adapter: audio.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41248)

  Source: [miniaudio.h:8555](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8555) · [LMX adapter: audio.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41248) · [miniaudio.h:8619](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8619) · [LMX adapter: audio.lm2:41248](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-41248)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_43db07900b25f719).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L54231)

  Retrieves a pointer to the context that owns the given device.

  **Call shape [`ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L54231):**

  ```lm2
  audio\miniaudio\ma_device_get_context(input_pDevice)
  ```

  **Implementation in header:** [miniaudio.h:44367](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44367) · [LMX adapter: audio.lm2:54224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54224)

  Source: [miniaudio.h:9047](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9047) · [LMX adapter: audio.lm2:54224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54224) · [miniaudio.h:9050](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9050) · [LMX adapter: audio.lm2:54224](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54224)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_98c66b934f7b05f4).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L48045)

  Retrieves information about the device.

  **Call shape [`ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L48045):**

  ```lm2
  audio\miniaudio\ma_device_get_info(input_pDevice input_type input_pDeviceInfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose information is being retrieved.

  type (in)
  The device type. This parameter is required for duplex devices. When retrieving device
  information, you are doing so for an individual playback or capture device.

  pDeviceInfo (out)
  A pointer to the `ma_device_info` that will receive the device information.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Unsafe. This should be considered unsafe because it may be calling into the backend which may or
  may not be safe.

  Callback Safety
  ---------------
  Unsafe. You should avoid calling this in the data callback because it may call into the backend
  which may or may not be safe.

  </details>

  **Implementation in header:** [miniaudio.h:44381](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44381) · [LMX adapter: audio.lm2:48033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48033)

  Source: [miniaudio.h:9058](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9058) · [LMX adapter: audio.lm2:48033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48033) · [miniaudio.h:9091](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9091) · [LMX adapter: audio.lm2:48033](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48033)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6fb6d921517d5e48).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54242)

  Helper function for retrieving the log object associated with the context that owns this device.

  **Call shape [`ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54242):**

  ```lm2
  audio\miniaudio\ma_device_get_log(input_pDevice)
  ```

  **Implementation in header:** [miniaudio.h:44376](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44376) · [LMX adapter: audio.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54235)

  Source: [miniaudio.h:9052](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9052) · [LMX adapter: audio.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54235) · [miniaudio.h:9055](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9055) · [LMX adapter: audio.lm2:54235](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54235)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_bee53da4dfd33992).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L48092)

  Retrieves the master volume factor for the device.

  **Call shape [`ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L48092):**

  ```lm2
  audio\miniaudio\ma_device_get_master_volume(input_pDevice input_pVolume)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose volume factor is being retrieved.

  pVolume (in)
  A pointer to the variable that will receive the volume factor. The returned value will be in the range of [0, 1].

  Return Value
  ------------
  MA_SUCCESS if successful.
  MA_INVALID_ARGS if pDevice is NULL.
  MA_INVALID_ARGS if pVolume is NULL.

  Thread Safety
  -------------
  Safe. This just a simple member retrieval.

  Callback Safety
  ---------------
  Safe.

  Remarks
  -------
  If an error occurs, `*pVolume` will be set to 0.

  See Also
  --------
  ma_device_set_master_volume()
  ma_device_set_master_volume_gain_db()
  ma_device_get_master_volume_gain_db()

  </details>

  **Implementation in header:** [miniaudio.h:44631](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44631) · [LMX adapter: audio.lm2:48083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48083)

  Source: [miniaudio.h:9422](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9422) · [LMX adapter: audio.lm2:48083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48083) · [miniaudio.h:9463](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9463) · [LMX adapter: audio.lm2:48083](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48083)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a5676c87f48cec7b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L48079)

  Retrieves the master gain in decibels.

  **Call shape [`ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L48079):**

  ```lm2
  audio\miniaudio\ma_device_get_master_volume_db(input_pDevice input_pGainDB)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose gain is being retrieved.

  pGainDB (in)
  A pointer to the variable that will receive the gain in decibels. The returned value will be <= 0.

  Return Value
  ------------
  MA_SUCCESS if successful.
  MA_INVALID_ARGS if pDevice is NULL.
  MA_INVALID_ARGS if pGainDB is NULL.

  Thread Safety
  -------------
  Safe. This just a simple member retrieval.

  Callback Safety
  ---------------
  Safe.

  Remarks
  -------
  If an error occurs, `*pGainDB` will be set to 0.

  See Also
  --------
  ma_device_set_master_volume_db()
  ma_device_set_master_volume()
  ma_device_get_master_volume()

  </details>

  **Implementation in header:** [miniaudio.h:44656](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44656) · [LMX adapter: audio.lm2:48070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48070)

  Source: [miniaudio.h:9512](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9512) · [LMX adapter: audio.lm2:48070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48070) · [miniaudio.h:9553](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9553) · [LMX adapter: audio.lm2:48070](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48070)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ee1f6f91f4b35d0).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L48009)

  Retrieves the name of the device.

  **Call shape [`ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L48009):**

  ```lm2
  audio\miniaudio\ma_device_get_name(input_pDevice input_type input_pName input_nameCap input_pLengthNotIncludingNullTerminator)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose information is being retrieved.

  type (in)
  The device type. This parameter is required for duplex devices. When retrieving device
  information, you are doing so for an individual playback or capture device.

  pName (out)
  A pointer to the buffer that will receive the name.

  nameCap (in)
  The capacity of the output buffer, including space for the null terminator.

  pLengthNotIncludingNullTerminator (out, optional)
  A pointer to the variable that will receive the length of the name, not including the null
  terminator.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Unsafe. This should be considered unsafe because it may be calling into the backend which may or
  may not be safe.

  Callback Safety
  ---------------
  Unsafe. You should avoid calling this in the data callback because it may call into the backend
  which may or may not be safe.

  Remarks
  -------
  If the name does not fully fit into the output buffer, it'll be truncated. You can pass in NULL to
  `pName` if you want to first get the length of the name for the purpose of memory allocation of the
  output buffer. Allocating a buffer of size `MA_MAX_DEVICE_NAME_LENGTH + 1` should be enough for
  most cases and will avoid the need for the inefficiency of calling this function twice.

  This is implemented in terms of `ma_device_get_info()`.

  </details>

  **Implementation in header:** [miniaudio.h:44417](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44417) · [LMX adapter: audio.lm2:47993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47993)

  Source: [miniaudio.h:9094](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9094) · [LMX adapter: audio.lm2:47993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47993) · [miniaudio.h:9144](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9144) · [LMX adapter: audio.lm2:47993](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47993)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_af89ab1c2928c463).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L53063)

  Retrieves the state of the device.

  **Call shape [`ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L53063):**

  ```lm2
  audio\miniaudio\ma_device_get_state(input_pDevice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose state is being retrieved.

  Return Value
  ------------
  The current state of the device. The return value will be one of the following:

  +-------------------------------+------------------------------------------------------------------------------+
  | ma_device_state_uninitialized | Will only be returned if the device is in the middle of initialization.      |
  +-------------------------------+------------------------------------------------------------------------------+
  | ma_device_state_stopped       | The device is stopped. The initial state of the device after initialization. |
  +-------------------------------+------------------------------------------------------------------------------+
  | ma_device_state_started       | The device started and requesting and/or delivering audio data.              |
  +-------------------------------+------------------------------------------------------------------------------+
  | ma_device_state_starting      | The device is in the process of starting.                                    |
  +-------------------------------+------------------------------------------------------------------------------+
  | ma_device_state_stopping      | The device is in the process of stopping.                                    |
  +-------------------------------+------------------------------------------------------------------------------+

  Thread Safety
  -------------
  Safe. This is implemented as a simple accessor. Note that if the device is started or stopped at the same time as this function is called,
  there's a possibility the return value could be out of sync. See remarks.

  Callback Safety
  ---------------
  Safe. This is implemented as a simple accessor.

  Remarks
  -------
  The general flow of a devices state goes like this:

  ```
  ma_device_init()  -> ma_device_state_uninitialized -> ma_device_state_stopped
  ma_device_start() -> ma_device_state_starting      -> ma_device_state_started
  ma_device_stop()  -> ma_device_state_stopping      -> ma_device_state_stopped
  ```

  When the state of the device is changed with `ma_device_start()` or `ma_device_stop()` at this same time as this function is called, the
  value returned by this function could potentially be out of sync. If this is significant to your program you need to implement your own
  synchronization.

  </details>

  **Implementation in header:** [miniaudio.h:44607](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44607) · [LMX adapter: audio.lm2:53057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53057)

  Source: [miniaudio.h:9270](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9270) · [LMX adapter: audio.lm2:53057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53057) · [miniaudio.h:9322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9322) · [LMX adapter: audio.lm2:53057](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53057)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_712895690acd6a43).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L48065)

  Called from the data callback of asynchronous backends to allow miniaudio to process the data and fire the miniaudio data callback.

  **Call shape [`ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L48065):**

  ```lm2
  audio\miniaudio\ma_device_handle_backend_data_callback(input_pDevice input_pOutput input_pInput input_frameCount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pDevice (in)
  A pointer to device whose processing the data callback.

  pOutput (out)
  A pointer to the buffer that will receive the output PCM frame data. On a playback device this must not be NULL. On a duplex device
  this can be NULL, in which case pInput must not be NULL.

  pInput (in)
  A pointer to the buffer containing input PCM frame data. On a capture device this must not be NULL. On a duplex device this can be
  NULL, in which case `pOutput` must not be NULL.

  frameCount (in)
  The number of frames being processed.

  Return Value
  ------------
  MA_SUCCESS if successful; any other result code otherwise.

  Thread Safety
  -------------
  This function should only ever be called from the internal data callback of the backend. It is safe to call this simultaneously between a
  playback and capture device in duplex setups.

  Callback Safety
  ---------------
  Do not call this from the miniaudio data callback. It should only ever be called from the internal data callback of the backend.

  Remarks
  -------
  If both `pOutput` and `pInput` are NULL, and error will be returned. In duplex scenarios, both `pOutput` and `pInput` can be non-NULL, in
  which case `pInput` will be processed first, followed by `pOutput`.

  If you are implementing a custom backend, and that backend uses a callback for data delivery, you'll need to call this from inside that
  callback.

  </details>

  **Implementation in header:** [miniaudio.h:44677](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44677) · [LMX adapter: audio.lm2:48050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48050)

  Source: [miniaudio.h:9556](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9556) · [LMX adapter: audio.lm2:48050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48050) · [miniaudio.h:9601](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9601) · [LMX adapter: audio.lm2:48050](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48050)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_0fa2b516b81f75ac).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L53076)

  **Call shape [`ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L53076):**

  ```lm2
  audio\miniaudio\ma_device_id_equal(input_pA input_pB)
  ```

  **Implementation in header:** [miniaudio.h:43332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43332) · [LMX adapter: audio.lm2:53068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53068)

  Source: [miniaudio.h:7072](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-7072) · [LMX adapter: audio.lm2:53068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53068) · [miniaudio.h:43332](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43332) · [LMX adapter: audio.lm2:53068](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53068)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_78286d8443fa0aef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L47396)

  Initializes a device.

  **Upstream usage excerpt:**

  ```c
  deviceConfig.capture.channels = encoder.config.channels;
  deviceConfig.sampleRate       = encoder.config.sampleRate;
  deviceConfig.dataCallback     = data_callback;
  deviceConfig.pUserData        = &encoder;

  result = ma_device_init(NULL, &deviceConfig, &device);
  if (result != MA_SUCCESS) {
      printf("Failed to initialize capture device.\n");
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L47396):**

  ```lm2
  audio\miniaudio\ma_device_init(input_pContext input_pConfig input_pDevice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A device represents a physical audio device. The idea is you send or receive audio data from the device to either play it back through a speaker, or capture it
  from a microphone. Whether or not you should send or receive data from the device (or both) depends on the type of device you are initializing which can be
  playback, capture, full-duplex or loopback. (Note that loopback mode is only supported on select backends.) Sending and receiving audio data to and from the
  device is done via a callback which is fired by miniaudio at periodic time intervals.

  The frequency at which data is delivered to and from a device depends on the size of its period. The size of the period can be defined in terms of PCM frames
  or milliseconds, whichever is more convenient. Generally speaking, the smaller the period, the lower the latency at the expense of higher CPU usage and
  increased risk of glitching due to the more frequent and granular data deliver intervals.

  The size of a period will depend on your requirements, but
  miniaudio's defaults should work fine for most scenarios. If you're building a game you should leave this fairly small, whereas if you're building a simple
  media player you can make it larger. Note that the period size you request is actually just a hint - miniaudio will tell the backend what you want, but the
  backend is ultimately responsible for what it gives you.

  You cannot assume you will get exactly what you ask for.

  When delivering data to and from a device you need to make sure it's in the correct format which you can set through the device configuration. You just set the
  format that you want to use and miniaudio will perform all of the necessary conversion for you internally. When delivering data to and from the callback you
  can assume the format is the same as what you requested when you initialized the device. See Remarks for more details on miniaudio's data conversion pipeline.

  Parameters
  ----------
  pContext (in, optional)
  A pointer to the context that owns the device. This can be null, in which case it creates a default context internally.

  pConfig (in)
  A pointer to the device configuration. Cannot be null. See remarks for details.

  pDevice (out)
  A pointer to the device object being initialized.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Unsafe. It is not safe to call this function simultaneously for different devices because some backends depend on and mutate global state. The same applies to
  calling this at the same time as `ma_device_uninit()`.

  Callback Safety
  ---------------
  Unsafe. It is not safe to call this inside any callback.

  Remarks
  -------
  Setting `pContext` to NULL will result in miniaudio creating a default context internally and is equivalent to passing in a context initialized like so:

  ```c
  ma_context_init(NULL, 0, NULL, &context);
  ```

  Do not set `pContext` to NULL if you are needing to open multiple devices. You can, however, use NULL when initializing the first device, and then use
  device.pContext for the initialization of other devices.

  The device can be configured via the `pConfig` argument. The config object is initialized with `ma_device_config_init()`. Individual configuration settings can
  then be set directly on the structure. Below are the members of the `ma_device_config` object.

  deviceType
  Must be `ma_device_type_playback`, `ma_device_type_capture`, `ma_device_type_duplex` of `ma_device_type_loopback`.

  sampleRate
  The sample rate, in hertz. The most common sample rates are 48000 and 44100. Setting this to 0 will use the device's native sample rate.

  periodSizeInFrames
  The desired size of a period in PCM frames. If this is 0, `periodSizeInMilliseconds` will be used instead. If both are 0 the default buffer size will
  be used depending on the selected performance profile. This value affects latency. See below for details.

  periodSizeInMilliseconds
  The desired size of a period in milliseconds. If this is 0, `periodSizeInFrames` will be used instead. If both are 0 the default buffer size will be
  used depending on the selected performance profile. The value affects latency. See below for details.

  periods
  The number of periods making up the device's entire buffer. The total buffer size is `periodSizeInFrames` or `periodSizeInMilliseconds` multiplied by
  this value. This is just a hint as backends will be the ones who ultimately decide how your periods will be configured.

  performanceProfile
  A hint to miniaudio as to the performance requirements of your program. Can be either `ma_performance_profile_low_latency` (default) or
  `ma_performance_profile_conservative`. This mainly affects the size of default buffers and can usually be left at its default value.

  noPreSilencedOutputBuffer
  When set to true, the contents of the output buffer passed into the data callback will be left undefined. When set to false (default), the contents of
  the output buffer will be cleared the zero. You can use this to avoid the overhead of zeroing out the buffer if you can guarantee that your data
  callback will write to every sample in the output buffer, or if you are doing your own clearing.

  noClip
  When set to true, the contents of the output buffer are left alone after returning and it will be left up to the backend itself to decide whether or
  not to clip. When set to false (default), the contents of the output buffer passed into the data callback will be clipped after returning. This only
  applies when the playback sample format is f32.

  noDisableDenormals
  By default, miniaudio will disable denormals when the data callback is called. Setting this to true will prevent the disabling of denormals.

  noFixedSizedCallback
  Allows miniaudio to fire the data callback with any frame count. When this is set to false (the default), the data callback will be fired with a
  consistent frame count as specified by `periodSizeInFrames` or `periodSizeInMilliseconds`. When set to true, miniaudio will fire the callback with
  whatever the backend requests, which could be anything.

  dataCallback
  The callback to fire whenever data is ready to be delivered to or from the device.

  notificationCallback
  The callback to fire when something has changed with the device, such as whether or not it has been started or stopped.

  pUserData
  The user data pointer to use with the device. You can access this directly from the device object like `device.pUserData`.

  resampling.algorithm
  The resampling algorithm to use when miniaudio needs to perform resampling between the rate specified by `sampleRate` and the device's native rate. The
  default value is `ma_resample_algorithm_linear`, and the quality can be configured with `resampling.linear.lpfOrder`.

  resampling.pBackendVTable
  A pointer to an optional vtable that can be used for plugging in a custom resampler.

  resampling.pBackendUserData
  A pointer that will passed to callbacks in pBackendVTable.

  resampling.linear.lpfOrder
  The linear resampler applies a low-pass filter as part of its processing for anti-aliasing. This setting controls the order of the filter. The higher
  the value, the better the quality, in general. Setting this to 0 will disable low-pass filtering altogether. The maximum value is
  `MA_MAX_FILTER_ORDER`. The default value is `min(4, MA_MAX_FILTER_ORDER)`.

  playback.pDeviceID
  A pointer to a `ma_device_id` structure containing the ID of the playback device to initialize. Setting this NULL (default) will use the system's
  default playback device. Retrieve the device ID from the `ma_device_info` structure, which can be retrieved using device enumeration.

  playback.format
  The sample format to use for playback. When set to `ma_format_unknown` the device's native format will be used. This can be retrieved after
  initialization from the device object directly with `device.playback.format`.

  playback.channels
  The number of channels to use for playback. When set to 0 the device's native channel count will be used. This can be retrieved after initialization
  from the device object directly with `device.playback.channels`.

  playback.pChannelMap
  The channel map to use for playback. When left empty, the device's native channel map will be used. This can be retrieved after initialization from the
  device object direct with `device.playback.pChannelMap`. When set, the buffer should contain `channels` items.

  playback.shareMode
  The preferred share mode to use for playback. Can be either `ma_share_mode_shared` (default) or `ma_share_mode_exclusive`. Note that if you specify
  exclusive mode, but it's not supported by the backend, initialization will fail. You can then fall back to shared mode if desired by changing this to
  ma_share_mode_shared and reinitializing.

  capture.pDeviceID
  A pointer to a `ma_device_id` structure containing the ID of the capture device to initialize. Setting this NULL (default) will use the system's
  default capture device. Retrieve the device ID from the `ma_device_info` structure, which can be retrieved using device enumeration.

  capture.format
  The sample format to use for capture. When set to `ma_format_unknown` the device's native format will be used. This can be retrieved after
  initialization from the device object directly with `device.capture.format`.

  capture.channels
  The number of channels to use for capture. When set to 0 the device's native channel count will be used. This can be retrieved after initialization
  from the device object directly with `device.capture.channels`.

  capture.pChannelMap
  The channel map to use for capture. When left empty, the device's native channel map will be used. This can be retrieved after initialization from the
  device object direct with `device.capture.pChannelMap`. When set, the buffer should contain `channels` items.

  capture.shareMode
  The preferred share mode to use for capture. Can be either `ma_share_mode_shared` (default) or `ma_share_mode_exclusive`. Note that if you specify
  exclusive mode, but it's not supported by the backend, initialization will fail. You can then fall back to shared mode if desired by changing this to
  ma_share_mode_shared and reinitializing.

  wasapi.noAutoConvertSRC
  WASAPI only. When set to true, disables WASAPI's automatic resampling and forces the use of miniaudio's resampler. Defaults to false.

  wasapi.noDefaultQualitySRC
  WASAPI only. Only used when `wasapi.noAutoConvertSRC` is set to false. When set to true, disables the use of `AUDCLNT_STREAMFLAGS_SRC_DEFAULT_QUALITY`.
  You should usually leave this set to false, which is the default.

  wasapi.noAutoStreamRouting
  WASAPI only. When set to true, disables automatic stream routing on the WASAPI backend. Defaults to false.

  wasapi.noHardwareOffloading
  WASAPI only. When set to true, disables the use of WASAPI's hardware offloading feature. Defaults to false.

  alsa.noMMap
  ALSA only. When set to true, disables MMap mode. Defaults to false.

  alsa.noAutoFormat
  ALSA only. When set to true, disables ALSA's automatic format conversion by including the SND_PCM_NO_AUTO_FORMAT flag. Defaults to false.

  alsa.noAutoChannels
  ALSA only. When set to true, disables ALSA's automatic channel conversion by including the SND_PCM_NO_AUTO_CHANNELS flag. Defaults to false.

  alsa.noAutoResample
  ALSA only. When set to true, disables ALSA's automatic resampling by including the SND_PCM_NO_AUTO_RESAMPLE flag. Defaults to false.

  pulse.pStreamNamePlayback
  PulseAudio only. Sets the stream name for playback.

  pulse.pStreamNameCapture
  PulseAudio only. Sets the stream name for capture.

  pulse.channelMap
  PulseAudio only. Sets the channel map that is requested from PulseAudio. See MA_PA_CHANNEL_MAP_* constants. Defaults to MA_PA_CHANNEL_MAP_AIFF.

  coreaudio.allowNominalSampleRateChange
  Core Audio only. Desktop only. When enabled, allows the sample rate of the device to be changed at the operating system level. This
  is disabled by default in order to prevent intrusive changes to the user's system. This is useful if you want to use a sample rate
  that is known to be natively supported by the hardware thereby avoiding the cost of resampling. When set to true, miniaudio will
  find the closest match between the sample rate requested in the device config and the sample rates natively supported by the
  hardware. When set to false, the sample rate currently set by the operating system will always be used.

  opensl.streamType
  OpenSL only. Explicitly sets the stream type. If left unset (`ma_opensl_stream_type_default`), the
  stream type will be left unset. Think of this as the type of audio you're playing.

  opensl.recordingPreset
  OpenSL only. Explicitly sets the type of recording your program will be doing. When left
  unset, the recording preset will be left unchanged.

  aaudio.usage
  AAudio only. Explicitly sets the nature of the audio the program will be consuming. When
  left unset, the usage will be left unchanged.

  aaudio.contentType
  AAudio only. Sets the content type. When left unset, the content type will be left unchanged.

  aaudio.inputPreset
  AAudio only. Explicitly sets the type of recording your program will be doing. When left
  unset, the input preset will be left unchanged.

  aaudio.noAutoStartAfterReroute
  AAudio only. Controls whether or not the device should be automatically restarted after a
  stream reroute. When set to false (default) the device will be restarted automatically;
  otherwise the device will be stopped.

  Once initialized, the device's config is immutable. If you need to change the config you will need to initialize a new device.

  After initializing the device it will be in a stopped state. To start it, use `ma_device_start()`.

  If both `periodSizeInFrames` and `periodSizeInMilliseconds` are set to zero, it will default to `MA_DEFAULT_PERIOD_SIZE_IN_MILLISECONDS_LOW_LATENCY` or
  `MA_DEFAULT_PERIOD_SIZE_IN_MILLISECONDS_CONSERVATIVE`, depending on whether or not `performanceProfile` is set to `ma_performance_profile_low_latency` or
  `ma_performance_profile_conservative`.

  If you request exclusive mode and the backend does not support it an error will be returned. For robustness, you may want to first try initializing the device
  in exclusive mode, and then fall back to shared mode if required. Alternatively you can just request shared mode (the default if you leave it unset in the
  config) which is the most reliable option.

  Some backends do not have a practical way of choosing whether or not the device should be exclusive or not (ALSA,
  for example) in which case it just acts as a hint. Unless you have special requirements you should try avoiding exclusive mode as it's intrusive to the user. Starting with Windows 10, miniaudio will use low-latency shared mode where possible which may make exclusive mode unnecessary.

  When sending or receiving data to/from a device, miniaudio will internally perform a format conversion to convert between the format specified by the config
  and the format used internally by the backend. If you pass in 0 for the sample format, channel count, sample rate _and_ channel map, data transmission will run
  on an optimized pass-through fast path. You can retrieve the format, channel count and sample rate by inspecting the `playback/capture.format`,
  `playback/capture.channels` and `sampleRate` members of the device object.

  When compiling for UWP you must ensure you call this function on the main UI thread because the operating system may need to present the user with a message
  asking for permissions. Please refer to the official documentation for ActivateAudioInterfaceAsync() for more information.

  ALSA Specific: When initializing the default device, requesting shared mode will try using the "dmix" device for playback and the "dsnoop" device for capture.
  If these fail it will try falling back to the "hw" device.

  Example 1 - Simple Initialization
  ---------------------------------
  This example shows how to initialize a simple playback device using a standard configuration. If you are just needing to do simple playback from the default
  playback device this is usually all you need.

  ```c
  ma_device_config config = ma_device_config_init(ma_device_type_playback);
  config.playback.format   = ma_format_f32;
  config.playback.channels = 2;
  config.sampleRate        = 48000;
  config.dataCallback      = ma_data_callback;
  config.pMyUserData       = pMyUserData;

  ma_device device;
  ma_result result = ma_device_init(NULL, &config, &device);
  if (result != MA_SUCCESS) {
  Error
  }
  ```

  Example 2 - Advanced Initialization
  -----------------------------------
  This example shows how you might do some more advanced initialization. In this hypothetical example we want to control the latency by setting the buffer size
  and period count. We also want to allow the user to be able to choose which device to output from which means we need a context so we can perform device
  enumeration.

  ```c
  ma_context context;
  ma_result result = ma_context_init(NULL, 0, NULL, &context);
  if (result != MA_SUCCESS) {
  Error
  }

  ma_device_info* pPlaybackDeviceInfos;
  ma_uint32 playbackDeviceCount;
  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, NULL, NULL);
  if (result != MA_SUCCESS) {
  Error
  }

  ... choose a device from pPlaybackDeviceInfos ...

  ma_device_config config = ma_device_config_init(ma_device_type_playback);
  config.playback.pDeviceID       = pMyChosenDeviceID;    // <-- Get this from the `id` member of one of the `ma_device_info` objects returned by ma_context_get_devices().
  config.playback.format          = ma_format_f32;
  config.playback.channels        = 2;
  config.sampleRate               = 48000;
  config.dataCallback             = ma_data_callback;
  config.pUserData                = pMyUserData;
  config.periodSizeInMilliseconds = 10;
  config.periods                  = 3;

  ma_device device;
  result = ma_device_init(&context, &config, &device);
  if (result != MA_SUCCESS) {
  Error
  }
  ```

  See Also
  --------
  ma_device_config_init()
  ma_device_uninit()
  ma_device_start()
  ma_context_init()
  ma_context_get_devices()
  ma_context_enumerate_devices()

  </details>

  **Implementation in header:** [miniaudio.h:43792](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43792) · [LMX adapter: audio.lm2:47381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47381)

  Source: [miniaudio.h:8622](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8622) · [LMX adapter: audio.lm2:47381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47381) · [miniaudio.h:8952](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8952) · [LMX adapter: audio.lm2:47381](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47381)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7acfdb504083d35f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43022)

  Initializes a device without a context, with extra parameters for controlling the configuration of the internal self-managed context.

  **Call shape [`ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43022):**

  ```lm2
  audio\miniaudio\ma_device_init_ex(input_backends input_backendCount input_pContextConfig input_pConfig input_pDevice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is the same as `ma_device_init()`, only instead of a context being passed in, the parameters from `ma_context_init()` are passed in instead. This function
  allows you to configure the internally created context.

  Parameters
  ----------
  backends (in, optional)
  A list of backends to try initializing, in priority order. Can be NULL, in which case it uses default priority order.

  backendCount (in, optional)
  The number of items in `backend`. Ignored if `backend` is NULL.

  pContextConfig (in, optional)
  The context configuration.

  pConfig (in)
  A pointer to the device configuration. Cannot be null. See remarks for details.

  pDevice (out)
  A pointer to the device object being initialized.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Unsafe. It is not safe to call this function simultaneously for different devices because some backends depend on and mutate global state. The same applies to
  calling this at the same time as `ma_device_uninit()`.

  Callback Safety
  ---------------
  Unsafe. It is not safe to call this inside any callback.

  Remarks
  -------
  You only need to use this function if you want to configure the context differently to its defaults. You should never use this function if you want to manage
  your own context.

  See the documentation for `ma_context_init()` for information on the different context configuration options.

  See Also
  --------
  ma_device_init()
  ma_device_uninit()
  ma_device_config_init()
  ma_context_init()

  </details>

  **Implementation in header:** [miniaudio.h:44201](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44201) · [LMX adapter: audio.lm2:43005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43005)

  Source: [miniaudio.h:8954](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8954) · [LMX adapter: audio.lm2:43005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43005) · [miniaudio.h:9010](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9010) · [LMX adapter: audio.lm2:43005](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43005)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8024296783d1dd7c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L53053)

  Determines whether or not the device is started.

  **Call shape [`ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L53053):**

  ```lm2
  audio\miniaudio\ma_device_is_started(input_pDevice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose start state is being retrieved.

  Return Value
  ------------
  True if the device is started, false otherwise.

  Thread Safety
  -------------
  Safe. If another thread calls `ma_device_start()` or `ma_device_stop()` at this same time as this function is called, there's a very small chance the return
  value will be out of sync.

  Callback Safety
  ---------------
  Safe. This is implemented as a simple accessor.

  See Also
  --------
  ma_device_start()
  ma_device_stop()

  </details>

  **Implementation in header:** [miniaudio.h:44602](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44602) · [LMX adapter: audio.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53047)

  Source: [miniaudio.h:9236](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9236) · [LMX adapter: audio.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53047) · [miniaudio.h:9267](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9267) · [LMX adapter: audio.lm2:53047](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-53047)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5119a54921c5d183).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52809)

  **Call shape [`ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52809):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_config_init()
  ```

  **Implementation in header:** [miniaudio.h:43207](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43207) · [LMX adapter: audio.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52804)

  Source: [miniaudio.h:6759](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6759) · [LMX adapter: audio.lm2:52804](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52804)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5a4cf8306652e4a9).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L45167)

  **Call shape [`ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L45167):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_init(input_pConfig input_pAllocationCallbacks input_pJobThread)
  ```

  **Implementation in header:** [miniaudio.h:43244](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43244) · [LMX adapter: audio.lm2:45155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45155)

  Source: [miniaudio.h:6768](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6768) · [LMX adapter: audio.lm2:45155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45155) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:45155](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-45155)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9ed9d1ba39ada0da).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L47988)

  **Call shape [`ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L47988):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_next(input_pJobThread input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:43316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43316) · [LMX adapter: audio.lm2:47979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47979)

  Source: [miniaudio.h:6771](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6771) · [LMX adapter: audio.lm2:47979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47979) · [miniaudio.h:43316](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43316) · [LMX adapter: audio.lm2:47979](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47979)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_cf65e5db2de6e764).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L47974)

  **Call shape [`ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L47974):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_post(input_pJobThread input_pJob)
  ```

  **Implementation in header:** [miniaudio.h:43307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43307) · [LMX adapter: audio.lm2:47965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47965)

  Source: [miniaudio.h:6770](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6770) · [LMX adapter: audio.lm2:47965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47965) · [miniaudio.h:43307](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43307) · [LMX adapter: audio.lm2:47965](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47965)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_eb7a46ee00bc59db).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47960)

  **Call shape [`ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L47960):**

  ```lm2
  audio\miniaudio\ma_device_job_thread_uninit(input_pJobThread input_pAllocationCallbacks)
  ```

  **Implementation in header:** [miniaudio.h:43286](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43286) · [LMX adapter: audio.lm2:47952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47952)

  Source: [miniaudio.h:6769](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-6769) · [LMX adapter: audio.lm2:47952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47952) · [miniaudio.h:4379](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-4379) · [LMX adapter: audio.lm2:47952](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47952)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_a891a2ef1f4d1914).

  **Further reading:** [DevDocs: Concurrency support (related C reference)](https://devdocs.io/c/thread) · [Wikipedia: Synchronization (computer science)](https://en.wikipedia.org/wiki/Synchronization_%28computer_science%29) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Concurrent computing](https://en.wikipedia.org/wiki/Concurrent_computing) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L48028)

  Performs post backend initialization routines for setting up internal data conversion.

  **Call shape [`ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L48028):**

  ```lm2
  audio\miniaudio\ma_device_post_init(input_pDevice input_deviceType input_pPlaybackDescriptor input_pCaptureDescriptor)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This should be called whenever the backend is initialized. The only time this should be called from
  outside of miniaudio is if you're implementing a custom backend, and you would only do it if you
  are reinitializing the backend due to rerouting or reinitializing for some reason.

  Parameters
  ----------
  pDevice [in]
  A pointer to the device.

  deviceType [in]
  The type of the device that was just reinitialized.

  pPlaybackDescriptor [in]
  The descriptor of the playback device containing the internal data format and buffer sizes.

  pPlaybackDescriptor [in]
  The descriptor of the capture device containing the internal data format and buffer sizes.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error otherwise.

  Thread Safety
  -------------
  Unsafe. This will be reinitializing internal data converters which may be in use by another thread.

  Callback Safety
  ---------------
  Unsafe. This will be reinitializing internal data converters which may be in use by the callback.

  Remarks
  -------
  For a duplex device, you can call this for only one side of the system. This is why the deviceType
  is specified as a parameter rather than deriving it from the device.

  You do not need to call this manually unless you are doing a custom backend, in which case you need
  only do it if you're manually performing rerouting or reinitialization.

  </details>

  **Implementation in header:** [miniaudio.h:42863](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-42863) · [LMX adapter: audio.lm2:48014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48014)

  Source: [miniaudio.h:9325](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9325) · [LMX adapter: audio.lm2:48014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48014) · [miniaudio.h:9371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9371) · [LMX adapter: audio.lm2:48014](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-48014)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_4a8e9ecbd1ac208f).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L47947)

  Sets the master volume factor for the device.

  **Call shape [`ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L47947):**

  ```lm2
  audio\miniaudio\ma_device_set_master_volume(input_pDevice input_volume)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The volume factor must be between 0 (silence) and 1 (full volume). Use `ma_device_set_master_volume_db()` to use decibel notation, where 0 is full volume and
  values less than 0 decreases the volume.

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose volume is being set.

  volume (in)
  The new volume factor. Must be >= 0.

  Return Value
  ------------
  MA_SUCCESS if the volume was set successfully.
  MA_INVALID_ARGS if pDevice is NULL.
  MA_INVALID_ARGS if volume is negative.

  Thread Safety
  -------------
  Safe. This just sets a local member of the device object.

  Callback Safety
  ---------------
  Safe. If you set the volume in the data callback, that data written to the output buffer will have the new volume applied.

  Remarks
  -------
  This applies the volume factor across all channels.

  This does not change the operating system's volume. It only affects the volume for the given `ma_device` object's audio stream.

  See Also
  --------
  ma_device_get_master_volume()
  ma_device_set_master_volume_db()
  ma_device_get_master_volume_db()

  </details>

  **Implementation in header:** [miniaudio.h:44616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44616) · [LMX adapter: audio.lm2:47939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47939)

  Source: [miniaudio.h:9374](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9374) · [LMX adapter: audio.lm2:47939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47939) · [miniaudio.h:9420](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9420) · [LMX adapter: audio.lm2:47939](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47939)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_621bf8bc0218852a).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L47935)

  Sets the master volume for the device as gain in decibels.

  **Call shape [`ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L47935):**

  ```lm2
  audio\miniaudio\ma_device_set_master_volume_db(input_pDevice input_gainDB)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  A gain of 0 is full volume, whereas a gain of < 0 will decrease the volume.

  Parameters
  ----------
  pDevice (in)
  A pointer to the device whose gain is being set.

  gainDB (in)
  The new volume as gain in decibels. Must be less than or equal to 0, where 0 is full volume and anything less than 0 decreases the volume.

  Return Value
  ------------
  MA_SUCCESS if the volume was set successfully.
  MA_INVALID_ARGS if pDevice is NULL.
  MA_INVALID_ARGS if the gain is > 0.

  Thread Safety
  -------------
  Safe. This just sets a local member of the device object.

  Callback Safety
  ---------------
  Safe. If you set the volume in the data callback, that data written to the output buffer will have the new volume applied.

  Remarks
  -------
  This applies the gain across all channels.

  This does not change the operating system's volume. It only affects the volume for the given `ma_device` object's audio stream.

  See Also
  --------
  ma_device_get_master_volume_gain_db()
  ma_device_set_master_volume()
  ma_device_get_master_volume()

  </details>

  **Implementation in header:** [miniaudio.h:44647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44647) · [LMX adapter: audio.lm2:47926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47926)

  Source: [miniaudio.h:9465](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9465) · [LMX adapter: audio.lm2:47926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47926) · [miniaudio.h:9510](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9510) · [LMX adapter: audio.lm2:47926](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47926)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_7ff739c5279d65a5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L54214)

  Starts the device. For playback devices this begins playback. For capture devices it begins recording.

  **Upstream usage excerpt:**

  ```c
  if (result != MA_SUCCESS) {
      printf("Failed to initialize capture device.\n");
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
      ma_device_uninit(&device);
      printf("Failed to start device.\n");
      return -3;
  }

  printf("Press Enter to stop recording...\n");
  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L54214):**

  ```lm2
  audio\miniaudio\ma_device_start(input_pDevice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use `ma_device_stop()` to stop the device.

  Parameters
  ----------
  pDevice (in)
  A pointer to the device to start.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Safe. It's safe to call this from any thread with the exception of the callback thread.

  Callback Safety
  ---------------
  Unsafe. It is not safe to call this inside any callback.

  Remarks
  -------
  For a playback device, this will retrieve an initial chunk of audio data from the client before returning. The reason for this is to ensure there is valid
  audio data in the buffer, which needs to be done before the device begins playback.

  This API waits until the backend device has been started for real by the worker thread. It also waits on a mutex for thread-safety.

  Do not call this in any callback.

  See Also
  --------
  ma_device_stop()

  </details>

  **Implementation in header:** [miniaudio.h:44456](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44456) · [LMX adapter: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54208)

  Source: [miniaudio.h:9147](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9147) · [LMX adapter: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54208) · [miniaudio.h:9188](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9188) · [LMX adapter: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54208)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_8d18e05cf0140d11).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L54220)

  Stops the device. For playback devices this stops playback. For capture devices it stops recording.

  **Call shape [`ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L54220):**

  ```lm2
  audio\miniaudio\ma_device_stop(input_pDevice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Use `ma_device_start()` to start the device again.

  Parameters
  ----------
  pDevice (in)
  A pointer to the device to stop.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Safe. It's safe to call this from any thread with the exception of the callback thread.

  Callback Safety
  ---------------
  Unsafe. It is not safe to call this inside any callback. Doing this will result in a deadlock.

  Remarks
  -------
  This API needs to wait on the worker thread to stop the backend device properly before returning. It also waits on a mutex for thread-safety. In addition, some
  backends need to wait for the device to finish playback/recording of the current fragment which can take some time (usually proportionate to the buffer size
  that was specified at initialization time).

  Backends are required to either pause the stream in-place or drain the buffer if pausing is not possible. The reason for this is that stopping the device and
  the resuming it with ma_device_start() (which you might do when your program loses focus) may result in a situation where those samples are never output to the
  speakers or received from the microphone which can in turn result in de-syncs.

  Do not call this in any callback.

  See Also
  --------
  ma_device_start()

  </details>

  **Implementation in header:** [miniaudio.h:44525](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44525) · [LMX adapter: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54208)

  Source: [miniaudio.h:9190](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9190) · [LMX adapter: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54208) · [miniaudio.h:9234](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9234) · [LMX adapter: audio.lm2:54208](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54208)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_30cffd2098af55ee).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54251)

  Uninitializes a device.

  **Upstream usage excerpt:**

  ```c
      return -2;
  }

  result = ma_device_start(&device);
  if (result != MA_SUCCESS) {
      ma_device_uninit(&device);
      printf("Failed to start device.\n");
      return -3;
  }

  printf("Press Enter to stop recording...\n");
  getchar();

  ```

  Choose a recording device and an output WAV filename. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54251):**

  ```lm2
  audio\miniaudio\ma_device_uninit(input_pDevice)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This will explicitly stop the device. You do not need to call `ma_device_stop()` beforehand, but it's harmless if you do.

  Parameters
  ----------
  pDevice (in)
  A pointer to the device to stop.

  Return Value
  ------------
  Nothing

  Thread Safety
  -------------
  Unsafe. As soon as this API is called the device should be considered undefined.

  Callback Safety
  ---------------
  Unsafe. It is not safe to call this inside any callback. Doing this will result in a deadlock.

  See Also
  --------
  ma_device_init()
  ma_device_stop()

  </details>

  **Implementation in header:** [miniaudio.h:44290](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-44290) · [LMX adapter: audio.lm2:54246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54246)

  Source: [miniaudio.h:9012](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9012) · [LMX adapter: audio.lm2:54246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54246) · [miniaudio.h:9044](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9044) · [LMX adapter: audio.lm2:54246](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54246)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_907875b9302d820b).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

<a id="family-audio-context"></a>
### Context and device selection

| Arguments | Meaning and use |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | miniaudio context and settings; `backends` lists `backendCount` allowed backends in selection order. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Device ID, type or index being queried. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Enumeration outputs: playback/capture device information and the corresponding array counts. |
| `callback`, `pUserData` | Device-enumeration callback and user data. |

- [`audio\GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59014)

  Use this function to get the name of a built in audio driver.

  **Result:** the name of the audio driver at the requested index, or NULL if an
  invalid index was specified.

  **Call shape [`SDL_GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59014):**

  ```lm2
  audio\sdl\GetAudioDriver(input_index)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The list of audio drivers is given in the order that they are normally
  initialized by default; the drivers that seem more reasonable to choose
  first (as far as the SDL developers believe) are earlier in the list.

  The names of drivers are all simple, low-ASCII identifiers, like "alsa",
  "coreaudio" or "wasapi". These never have Unicode characters, and are not
  meant to be proper names.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetNumAudioDrivers

  </details>

  **C implementation:** [SDL_audio.c:137](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-137)

  Source: [SDL_audio.h:482](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-482) · [LMX adapter: audio.lm2:59007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59007) · [SDL_audio.h:504](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-504) · [LMX adapter: audio.lm2:59007](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59007)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_44472fe312568b45).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioDriver](https://wiki.libsdl.org/SDL3/SDL_GetAudioDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L59624)

  Get a list of currently-connected audio playback devices.

  **Result:** a 0 terminated array of device instance IDs or NULL on error; call
  SDL_GetError() for more information. This should be freed with
  SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L59624):**

  ```lm2
  audio\sdl\GetAudioPlaybackDevices(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns of list of available devices that play sound, perhaps to
  speakers or headphones ("playback" devices). If you want devices that
  record audio, like a microphone ("recording" devices), use
  SDL_GetAudioRecordingDevices() instead.

  This only returns a list of physical devices; it will not have any device
  IDs returned by SDL_OpenAudioDevice().

  If this function returns NULL, to signify an error, `*count` will be set to
  zero.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenAudioDevice
  sa: SDL_GetAudioRecordingDevices

  </details>

  **C implementation:** [SDL_audio.c:1531](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1531)

  Source: [SDL_audio.h:522](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-522) · [LMX adapter: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59616) · [SDL_audio.h:549](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-549) · [LMX adapter: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_b47024f170b18490).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioPlaybackDevices](https://wiki.libsdl.org/SDL3/SDL_GetAudioPlaybackDevices) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L59632)

  Get a list of currently-connected audio recording devices.

  **Result:** a 0 terminated array of device instance IDs, or NULL on failure;
  call SDL_GetError() for more information. This should be freed
  with SDL_free() when it is no longer needed.

  **Call shape [`SDL_GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L59632):**

  ```lm2
  audio\sdl\GetAudioRecordingDevices(input_count)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This returns of list of available devices that record audio, like a
  microphone ("recording" devices). If you want devices that play sound,
  perhaps to speakers or headphones ("playback" devices), use
  SDL_GetAudioPlaybackDevices() instead.

  This only returns a list of physical devices; it will not have any device
  IDs returned by SDL_OpenAudioDevice().

  If this function returns NULL, to signify an error, `*count` will be set to
  zero.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_OpenAudioDevice
  sa: SDL_GetAudioPlaybackDevices

  </details>

  **C implementation:** [SDL_audio.c:1536](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-1536)

  Source: [SDL_audio.h:551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-551) · [LMX adapter: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59616) · [SDL_audio.h:578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-578) · [LMX adapter: audio.lm2:59616](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59616)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_88a2deb17b97a569).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetAudioRecordingDevices](https://wiki.libsdl.org/SDL3/SDL_GetAudioRecordingDevices) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59459)

  Get the name of the current audio driver.

  **Result:** the name of the current audio driver or NULL if no driver has been
  initialized.

  **Call shape [`SDL_GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L59459):**

  ```lm2
  audio\sdl\GetCurrentAudioDriver()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The names of drivers are all simple, low-ASCII identifiers, like "alsa",
  "coreaudio" or "wasapi". These never have Unicode characters, and are not
  meant to be proper names.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_audio.c:146](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-146)

  Source: [SDL_audio.h:506](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-506) · [LMX adapter: audio.lm2:59452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59452) · [SDL_audio.h:520](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-520) · [LMX adapter: audio.lm2:59452](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59452)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_cf0f072da36961f2).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetCurrentAudioDriver](https://wiki.libsdl.org/SDL3/SDL_GetCurrentAudioDriver) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L59469)

  Use this function to get the number of built-in audio drivers.

  **Result:** the number of built-in audio drivers.

  **Call shape [`SDL_GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L59469):**

  ```lm2
  audio\sdl\GetNumAudioDrivers()
  ```

  <a id="worked-capi_d863c631c07a84cc"></a>
  **LMX example · `SDL_GetNumAudioDrivers`**

  Check whether SDL includes at least one audio driver.

  ```lm2
  HasAudioDriver:
      return: int
      run:
          int: count := audio\sdl\GetNumAudioDrivers()
          return: count > 0
  ```

  A positive count means a driver is present. Opening a particular device is a separate check.

  <details>
  <summary>Details from the library documentation</summary>

  This function returns a hardcoded number. This never returns a negative
  value; if there are no drivers compiled into this build of SDL, this
  function returns zero. The presence of a driver in this list does not mean
  it will function, it just means SDL is capable of interacting with that
  interface. For example, a build of SDL might have esound support, but if
  there's no esound server available, SDL's esound driver would fail if used.

  By default, SDL tries all drivers, in its preferred order, until one is
  found to be usable.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  sa: SDL_GetAudioDriver

  </details>

  **C implementation:** [SDL_audio.c:109](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-109)

  Source: [SDL_audio.h:459](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-459) · [LMX adapter: audio.lm2:59462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59462) · [SDL_audio.h:480](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-480) · [LMX adapter: audio.lm2:59462](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-59462)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_d863c631c07a84cc).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_GetNumAudioDrivers](https://wiki.libsdl.org/SDL3/SDL_GetNumAudioDrivers) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L58816)

  Determine if an audio device is physical (instead of logical).

  **Result:** true if devid is a physical device, false if it is logical.

  **Call shape [`SDL_IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L58816):**

  ```lm2
  audio\sdl\IsAudioDevicePhysical(input_devid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  An SDL_AudioDeviceID that represents physical hardware is a physical
  device; there is one for each piece of hardware that SDL can see. Logical
  devices are created by calling SDL_OpenAudioDevice or
  SDL_OpenAudioDeviceStream, and while each is associated with a physical
  device, there can be any number of logical devices on one physical device.

  For the most part, logical and physical IDs are interchangeable--if you try
  to open a logical device, SDL understands to assign that effort to the
  underlying physical device, etc. However, it might be useful to know if an
  arbitrary device ID is physical or logical. This function reports which.

  This function may return either true or false for invalid device IDs.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_audio.c:371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-371)

  Source: [SDL_audio.h:739](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-739) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802) · [SDL_audio.h:762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-762) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_92a29ba255697a87).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_IsAudioDevicePhysical](https://wiki.libsdl.org/SDL3/SDL_IsAudioDevicePhysical) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L58823)

  Determine if an audio device is a playback device (instead of recording).

  **Result:** true if devid is a playback device, false if it is recording.

  **Call shape [`SDL_IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L58823):**

  ```lm2
  audio\sdl\IsAudioDevicePlayback(input_devid)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function may return either true or false for invalid device IDs.

  threadsafety: It is safe to call this function from any thread.

  since: This function is available since SDL 3.2.0.

  </details>

  **C implementation:** [SDL_audio.c:383](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Fsrc%2Faudio%2FSDL_audio.c&lang=en#line-383)

  Source: [SDL_audio.h:764](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-764) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802) · [SDL_audio.h:776](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fsdl3%2Finclude%2FSDL3%2FSDL_audio.h&lang=en#line-776) · [LMX adapter: audio.lm2:58802](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-58802)

  [Full method reference](../../docs/core_catalog/bindings/help/platform_extra_sdl3.md#method-capi_39aaab637839f5a6).

  **Further reading:** [DevDocs: Pointer declaration (related C type)](https://devdocs.io/c/language/pointer) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Simple DirectMedia Layer](https://en.wikipedia.org/wiki/Simple_DirectMedia_Layer) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Documentation: SDL_IsAudioDevicePlayback](https://wiki.libsdl.org/SDL3/SDL_IsAudioDevicePlayback) · [Repository: sdl3](https://github.com/libsdl-org/SDL)

- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52777)

  Initializes a `ma_context_config` object.

  **Call shape [`ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L52777):**

  ```lm2
  audio\miniaudio\ma_context_config_init()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return Value
  ------------
  A `ma_context_config` initialized to defaults.

  Remarks
  -------
  You must always use this to initialize the default state of the `ma_context_config` object. Not using this will result in your program breaking when miniaudio
  is updated and new members are added to `ma_context_config`. It also sets logical defaults.

  You can override members of the returned object by changing it's members directly.

  See Also
  --------
  ma_context_init()

  </details>

  **Implementation in header:** [miniaudio.h:43351](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43351) · [LMX adapter: audio.lm2:52771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52771)

  Source: [miniaudio.h:8087](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8087) · [LMX adapter: audio.lm2:52771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52771) · [miniaudio.h:8108](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8108) · [LMX adapter: audio.lm2:52771](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52771)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_9bb5b483df4261d7).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L47376)

  Enumerates over every device (both playback and capture).

  **Call shape [`ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L47376):**

  ```lm2
  audio\miniaudio\ma_context_enumerate_devices(input_pContext input_callback input_pUserData)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is a lower-level enumeration function to the easier to use `ma_context_get_devices()`. Use `ma_context_enumerate_devices()` if you would rather not incur
  an internal heap allocation, or it simply suits your code better.

  Note that this only retrieves the ID and name/description of the device. The reason for only retrieving basic information is that it would otherwise require
  opening the backend device in order to probe it for more detailed information which can be inefficient. Consider using `ma_context_get_device_info()` for this,
  but don't call it from within the enumeration callback.

  Returning false from the callback will stop enumeration. Returning true will continue enumeration.

  Parameters
  ----------
  pContext (in)
  A pointer to the context performing the enumeration.

  callback (in)
  The callback to fire for each enumerated device.

  pUserData (in)
  A pointer to application-defined data passed to the callback.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Safe. This is guarded using a simple mutex lock.

  Remarks
  -------
  Do _not_ assume the first enumerated device of a given type is the default device.

  Some backends and platforms may only support default playback and capture devices.

  In general, you should not do anything complicated from within the callback. In particular, do not try initializing a device from within the callback. Also,
  do not try to call `ma_context_get_device_info()` from within the callback.

  Consider using `ma_context_get_devices()` for a simpler and safer API, albeit at the expense of an internal heap allocation.

  Example 1 - Simple Enumeration
  ------------------------------
  ma_bool32 ma_device_enum_callback(ma_context* pContext, ma_device_type deviceType, const ma_device_info* pInfo, void* pUserData)
  {
  printf("Device Name: %s\n", pInfo->name);
  return MA_TRUE;
  }

  ma_result result = ma_context_enumerate_devices(&context, my_device_enum_callback, pMyUserData);
  if (result != MA_SUCCESS) {
  Error.
  }

  See Also
  --------
  ma_context_get_devices()

  </details>

  **Implementation in header:** [miniaudio.h:43616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43616) · [LMX adapter: audio.lm2:47366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47366)

  Source: [miniaudio.h:8373](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8373) · [LMX adapter: audio.lm2:47366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47366) · [miniaudio.h:8438](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8438) · [LMX adapter: audio.lm2:47366](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47366)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_c6060b310ac492b5).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L47361)

  Retrieves information about a device of the given type, with the specified ID and share mode.

  **Call shape [`ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L47361):**

  ```lm2
  audio\miniaudio\ma_context_get_device_info(input_pContext input_deviceType input_pDeviceID input_pDeviceInfo)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pContext (in)
  A pointer to the context performing the query.

  deviceType (in)
  The type of the device being queried. Must be either `ma_device_type_playback` or `ma_device_type_capture`.

  pDeviceID (in)
  The ID of the device being queried.

  pDeviceInfo (out)
  A pointer to the `ma_device_info` structure that will receive the device information.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Safe. This is guarded using a simple mutex lock.

  Remarks
  -------
  Do _not_ call this from within the `ma_context_enumerate_devices()` callback.

  It's possible for a device to have different information and capabilities depending on whether or not it's opened in shared or exclusive mode. For example, in
  shared mode, WASAPI always uses floating point samples for mixing, but in exclusive mode it can be anything. Therefore, this function allows you to specify
  which share mode you want information for. Note that not all backends and devices support shared or exclusive mode, in which case this function will fail if
  the requested share mode is unsupported.

  This leaves pDeviceInfo unmodified in the result of an error.

  </details>

  **Implementation in header:** [miniaudio.h:43741](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43741) · [LMX adapter: audio.lm2:47347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47347)

  Source: [miniaudio.h:8495](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8495) · [LMX adapter: audio.lm2:47347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47347) · [miniaudio.h:8535](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8535) · [LMX adapter: audio.lm2:47347](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47347)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_38e917f76ff09e50).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L47419)

  Retrieves basic information about every active playback and/or capture device.

  **Upstream usage excerpt:**

  ```c
  if (ma_context_init(NULL, 0, NULL, &context) != MA_SUCCESS) {
      printf("Failed to initialize context.\n");
      return -2;
  }

  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, &pCaptureDeviceInfos, &captureDeviceCount);
  if (result != MA_SUCCESS) {
      printf("Failed to retrieve device information.\n");
      return -3;
  }

  printf("Playback Devices\n");
  for (iDevice = 0; iDevice < playbackDeviceCount; ++iDevice) {
  ```

  The available audio interfaces depend on the system. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L47419):**

  ```lm2
  audio\miniaudio\ma_context_get_devices(input_pContext input_ppPlaybackDeviceInfos input_pPlaybackDeviceCount input_ppCaptureDeviceInfos input_pCaptureDeviceCount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This function will allocate memory internally for the device lists and return a pointer to them through the `ppPlaybackDeviceInfos` and `ppCaptureDeviceInfos`
  parameters. If you do not want to incur the overhead of these allocations consider using `ma_context_enumerate_devices()` which will instead use a callback.

  Note that this only retrieves the ID and name/description of the device. The reason for only retrieving basic information is that it would otherwise require
  opening the backend device in order to probe it for more detailed information which can be inefficient. Consider using `ma_context_get_device_info()` for this,
  but don't call it from within the enumeration callback.

  Parameters
  ----------
  pContext (in)
  A pointer to the context performing the enumeration.

  ppPlaybackDeviceInfos (out)
  A pointer to a pointer that will receive the address of a buffer containing the list of `ma_device_info` structures for playback devices.

  pPlaybackDeviceCount (out)
  A pointer to an unsigned integer that will receive the number of playback devices.

  ppCaptureDeviceInfos (out)
  A pointer to a pointer that will receive the address of a buffer containing the list of `ma_device_info` structures for capture devices.

  pCaptureDeviceCount (out)
  A pointer to an unsigned integer that will receive the number of capture devices.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Unsafe. Since each call to this function invalidates the pointers from the previous call, you should not be calling this simultaneously across multiple
  threads. Instead, you need to make a copy of the returned data with your own higher level synchronization.

  Remarks
  -------
  It is _not_ safe to assume the first device in the list is the default device.

  You can pass in NULL for the playback or capture lists in which case they'll be ignored.

  The returned pointers will become invalid upon the next call this this function, or when the context is uninitialized. Do not free the returned pointers.

  See Also
  --------
  ma_context_enumerate_devices()

  </details>

  **Implementation in header:** [miniaudio.h:43686](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43686) · [LMX adapter: audio.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47401)

  Source: [miniaudio.h:8440](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8440) · [LMX adapter: audio.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47401) · [miniaudio.h:8493](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8493) · [LMX adapter: audio.lm2:47401](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47401)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_ec1384de8c3142ef).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54125)

  Retrieves a pointer to the log object associated with this context.

  **Call shape [`ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L54125):**

  ```lm2
  audio\miniaudio\ma_context_get_log(input_pContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Remarks
  -------
  Pass the returned pointer to `ma_log_post()`, `ma_log_postv()` or `ma_log_postf()` to post a log
  message.

  You can attach your own logging callback to the log with `ma_log_register_callback()`

  Return Value
  ------------
  A pointer to the `ma_log` object that the context uses to post log messages. If some error occurs,
  NULL will be returned.

  </details>

  **Implementation in header:** [miniaudio.h:43606](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43606) · [LMX adapter: audio.lm2:54118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54118)

  Source: [miniaudio.h:8354](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8354) · [LMX adapter: audio.lm2:54118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54118) · [miniaudio.h:8371](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8371) · [LMX adapter: audio.lm2:54118](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54118)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_60d80bb2a68020ec).

  **Further reading:** [DevDocs: log (related C operation)](https://devdocs.io/c/numeric/math/log) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L43040)

  Initializes a context.

  **Upstream usage excerpt:**

  ```c
  ma_uint32 playbackDeviceCount;
  ma_device_info* pCaptureDeviceInfos;
  ma_uint32 captureDeviceCount;
  ma_uint32 iDevice;

  if (ma_context_init(NULL, 0, NULL, &context) != MA_SUCCESS) {
      printf("Failed to initialize context.\n");
      return -2;
  }

  result = ma_context_get_devices(&context, &pPlaybackDeviceInfos, &playbackDeviceCount, &pCaptureDeviceInfos, &captureDeviceCount);
  if (result != MA_SUCCESS) {
      printf("Failed to retrieve device information.\n");
  ```

  The available audio interfaces depend on the system. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L43040):**

  ```lm2
  audio\miniaudio\ma_context_init(input_backends input_backendCount input_pConfig input_pContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  The context is used for selecting and initializing an appropriate backend and to represent the backend at a more global level than that of an individual
  device. There is one context to many devices, and a device is created from a context. A context is required to enumerate devices.

  Parameters
  ----------
  backends (in, optional)
  A list of backends to try initializing, in priority order. Can be NULL, in which case it uses default priority order.

  backendCount (in, optional)
  The number of items in `backend`. Ignored if `backend` is NULL.

  pConfig (in, optional)
  The context configuration.

  pContext (in)
  A pointer to the context object being initialized.

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Unsafe. Do not call this function across multiple threads as some backends read and write to global state.

  Remarks
  -------
  When `backends` is NULL, the default priority order will be used. Below is a list of backends in priority order:

  |-------------|-----------------------|--------------------------------------------------------|
  | Name        | Enum Name             | Supported Operating Systems                            |
  |-------------|-----------------------|--------------------------------------------------------|
  | WASAPI      | ma_backend_wasapi     | Windows Vista+                                         |
  | DirectSound | ma_backend_dsound     | Windows XP+                                            |
  | WinMM       | ma_backend_winmm      | Windows XP+ (may work on older versions, but untested) |
  | Core Audio  | ma_backend_coreaudio  | macOS, iOS                                             |
  | ALSA        | ma_backend_alsa       | Linux                                                  |
  | PulseAudio  | ma_backend_pulseaudio | Cross Platform (disabled on Windows, BSD and Android)  |
  | JACK        | ma_backend_jack       | Cross Platform (disabled on BSD and Android)           |
  | sndio       | ma_backend_sndio      | OpenBSD                                                |
  | audio(4)    | ma_backend_audio4     | NetBSD, OpenBSD                                        |
  | OSS         | ma_backend_oss        | FreeBSD                                                |
  | AAudio      | ma_backend_aaudio     | Android 8+                                             |
  | OpenSL|ES   | ma_backend_opensl     | Android (API level 16+)                                |
  | Web Audio   | ma_backend_webaudio   | Web (via Emscripten)                                   |
  | Null        | ma_backend_null       | Cross Platform (not used on Web)                       |
  |-------------|-----------------------|--------------------------------------------------------|

  The context can be configured via the `pConfig` argument. The config object is initialized with `ma_context_config_init()`. Individual configuration settings
  can then be set directly on the structure. Below are the members of the `ma_context_config` object.

  pLog
  A pointer to the `ma_log` to post log messages to. Can be NULL if the application does not
  require logging. See the `ma_log` API for details on how to use the logging system.

  threadPriority
  The desired priority to use for the audio thread. Allowable values include the following:

  |--------------------------------------|
  | Thread Priority                      |
  |--------------------------------------|
  | ma_thread_priority_idle              |
  | ma_thread_priority_lowest            |
  | ma_thread_priority_low               |
  | ma_thread_priority_normal            |
  | ma_thread_priority_high              |
  | ma_thread_priority_highest (default) |
  | ma_thread_priority_realtime          |
  | ma_thread_priority_default           |
  |--------------------------------------|

  threadStackSize
  The desired size of the stack for the audio thread. Defaults to the operating system's default.

  pUserData
  A pointer to application-defined data. This can be accessed from the context object directly such as `context.pUserData`.

  allocationCallbacks
  Structure containing custom allocation callbacks. Leaving this at defaults will cause it to use MA_MALLOC, MA_REALLOC and MA_FREE. These allocation
  callbacks will be used for anything tied to the context, including devices.

  alsa.useVerboseDeviceEnumeration
  ALSA will typically enumerate many different devices which can be intrusive and not user-friendly. To combat this, miniaudio will enumerate only unique
  card/device pairs by default. The problem with this is that you lose a bit of flexibility and control. Setting alsa.useVerboseDeviceEnumeration makes
  it so the ALSA backend includes all devices. Defaults to false.

  pulse.pApplicationName
  PulseAudio only. The application name to use when initializing the PulseAudio context with `pa_context_new()`.

  pulse.pServerName
  PulseAudio only. The name of the server to connect to with `pa_context_connect()`.

  pulse.tryAutoSpawn
  PulseAudio only. Whether or not to try automatically starting the PulseAudio daemon. Defaults to false. If you set this to true, keep in mind that
  miniaudio uses a trial and error method to find the most appropriate backend, and this will result in the PulseAudio daemon starting which may be
  intrusive for the end user.

  coreaudio.sessionCategory
  iOS only. The session category to use for the shared AudioSession instance. Below is a list of allowable values and their Core Audio equivalents.

  |-----------------------------------------|-------------------------------------|
  | miniaudio Token                         | Core Audio Token                    |
  |-----------------------------------------|-------------------------------------|
  | ma_ios_session_category_ambient         | AVAudioSessionCategoryAmbient       |
  | ma_ios_session_category_solo_ambient    | AVAudioSessionCategorySoloAmbient   |
  | ma_ios_session_category_playback        | AVAudioSessionCategoryPlayback      |
  | ma_ios_session_category_record          | AVAudioSessionCategoryRecord        |
  | ma_ios_session_category_play_and_record | AVAudioSessionCategoryPlayAndRecord |
  | ma_ios_session_category_multi_route     | AVAudioSessionCategoryMultiRoute    |
  | ma_ios_session_category_none            | AVAudioSessionCategoryAmbient       |
  | ma_ios_session_category_default         | AVAudioSessionCategoryAmbient       |
  |-----------------------------------------|-------------------------------------|

  coreaudio.sessionCategoryOptions
  iOS only. Session category options to use with the shared AudioSession instance. Below is a list of allowable values and their Core Audio equivalents.

  |---------------------------------------------------------------------------|------------------------------------------------------------------|
  | miniaudio Token                                                           | Core Audio Token                                                 |
  |---------------------------------------------------------------------------|------------------------------------------------------------------|
  | ma_ios_session_category_option_mix_with_others                            | AVAudioSessionCategoryOptionMixWithOthers                        |
  | ma_ios_session_category_option_duck_others                                | AVAudioSessionCategoryOptionDuckOthers                           |
  | ma_ios_session_category_option_allow_bluetooth                            | AVAudioSessionCategoryOptionAllowBluetooth                       |
  | ma_ios_session_category_option_default_to_speaker                         | AVAudioSessionCategoryOptionDefaultToSpeaker                     |
  | ma_ios_session_category_option_interrupt_spoken_audio_and_mix_with_others | AVAudioSessionCategoryOptionInterruptSpokenAudioAndMixWithOthers |
  | ma_ios_session_category_option_allow_bluetooth_a2dp                       | AVAudioSessionCategoryOptionAllowBluetoothA2DP                   |
  | ma_ios_session_category_option_allow_air_play                             | AVAudioSessionCategoryOptionAllowAirPlay                         |
  |---------------------------------------------------------------------------|------------------------------------------------------------------|

  coreaudio.noAudioSessionActivate
  iOS only. When set to true, does not perform an explicit [[AVAudioSession sharedInstace] setActive:true] on initialization.

  coreaudio.noAudioSessionDeactivate
  iOS only. When set to true, does not perform an explicit [[AVAudioSession sharedInstace] setActive:false] on uninitialization.

  jack.pClientName
  The name of the client to pass to `jack_client_open()`.

  jack.tryStartServer
  Whether or not to try auto-starting the JACK server. Defaults to false.

  It is recommended that only a single context is active at any given time because it's a bulky data structure which performs run-time linking for the
  relevant backends every time it's initialized.

  The location of the context cannot change throughout it's lifetime. Consider allocating the `ma_context` object with `malloc()` if this is an issue. The
  reason for this is that a pointer to the context is stored in the `ma_device` structure.

  Example 1 - Default Initialization
  ----------------------------------
  The example below shows how to initialize the context using the default configuration.

  ```c
  ma_context context;
  ma_result result = ma_context_init(NULL, 0, NULL, &context);
  if (result != MA_SUCCESS) {
  Error.
  }
  ```

  Example 2 - Custom Configuration
  --------------------------------
  The example below shows how to initialize the context using custom backend priorities and a custom configuration. In this hypothetical example, the program
  wants to prioritize ALSA over PulseAudio on Linux. They also want to avoid using the WinMM backend on Windows because it's latency is too high. They also
  want an error to be returned if no valid backend is available which they achieve by excluding the Null backend.

  For the configuration, the program wants to capture any log messages so they can, for example, route it to a log file and user interface.

  ```c
  ma_backend backends[] = {
  ma_backend_alsa,
  ma_backend_pulseaudio,
  ma_backend_wasapi,
  ma_backend_dsound
  };

  ma_log log;
  ma_log_init(&log);
  ma_log_register_callback(&log, ma_log_callback_init(my_log_callbac, pMyLogUserData));

  ma_context_config config = ma_context_config_init();
  config.pLog = &log; // Specify a custom log object in the config so any logs that are posted from ma_context_init() are captured.

  ma_context context;
  ma_result result = ma_context_init(backends, sizeof(backends)/sizeof(backends[0]), &config, &context);
  if (result != MA_SUCCESS) {
  Error.
  if (result == MA_NO_BACKEND) {
  Couldn't find an appropriate backend.
  }
  }

  You could also attach a log callback post-initialization:
  ma_log_register_callback(ma_context_get_log(&context), ma_log_callback_init(my_log_callback, pMyLogUserData));
  ```

  See Also
  --------
  ma_context_config_init()
  ma_context_uninit()

  </details>

  **Implementation in header:** [miniaudio.h:43359](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43359) · [LMX adapter: audio.lm2:43027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43027)

  Source: [miniaudio.h:8110](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8110) · [LMX adapter: audio.lm2:43027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43027) · [miniaudio.h:8320](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8320) · [LMX adapter: audio.lm2:43027](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-43027)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_5da0b77154ebe0fa).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L54103)

  Determines if the given context supports loopback mode.

  **Call shape [`ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L54103):**

  ```lm2
  audio\miniaudio\ma_context_is_loopback_supported(input_pContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pContext (in)
  A pointer to the context getting queried.

  Return Value
  ------------
  MA_TRUE if the context supports loopback mode; MA_FALSE otherwise.

  </details>

  **Implementation in header:** [miniaudio.h:43772](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43772) · [LMX adapter: audio.lm2:54097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54097)

  Source: [miniaudio.h:8537](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8537) · [LMX adapter: audio.lm2:54097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54097) · [miniaudio.h:8551](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8551) · [LMX adapter: audio.lm2:54097](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54097)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_67b82b63ddb90591).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L52876)

  Retrieves the size of the ma_context object.

  **Call shape [`ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L52876):**

  ```lm2
  audio\miniaudio\ma_context_sizeof()
  ```

  <details>
  <summary>Details from the library documentation</summary>

  This is mainly for the purpose of bindings to know how much memory to allocate.

  </details>

  **Implementation in header:** [miniaudio.h:43600](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43600) · [LMX adapter: audio.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52870)

  Source: [miniaudio.h:8347](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8347) · [LMX adapter: audio.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52870) · [miniaudio.h:8352](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8352) · [LMX adapter: audio.lm2:52870](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-52870)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_796535609c793127).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54114)

  Uninitializes a context.

  **Upstream usage excerpt:**

  ```c
      for (iDevice = 0; iDevice < captureDeviceCount; ++iDevice) {
          printf("    %u: %s\n", iDevice, pCaptureDeviceInfos[iDevice].name);
      }


      ma_context_uninit(&context);

      (void)argc;
      (void)argv;
      return 0;
  }
  ```

  The available audio interfaces depend on the system. Example license — Unlicense OR MIT-0.

  **Call shape [`ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L54114):**

  ```lm2
  audio\miniaudio\ma_context_uninit(input_pContext)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Return Value
  ------------
  MA_SUCCESS if successful; any other error code otherwise.

  Thread Safety
  -------------
  Unsafe. Do not call this function across multiple threads as some backends read and write to global state.

  Remarks
  -------
  Results are undefined if you call this while any device created by this context is still active.

  See Also
  --------
  ma_context_init()

  </details>

  **Implementation in header:** [miniaudio.h:43578](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-43578) · [LMX adapter: audio.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54107)

  Source: [miniaudio.h:8322](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8322) · [LMX adapter: audio.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54107) · [miniaudio.h:8345](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-8345) · [LMX adapter: audio.lm2:54107](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-54107)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_91de30e826d10485).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L42968)

  Retrieves the backend enum from the given name.

  **Call shape [`ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L42968):**

  ```lm2
  audio\miniaudio\ma_get_backend_from_name(input_pBackendName input_pBackend)
  ```

  **Implementation in header:** [miniaudio.h:19625](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19625) · [LMX adapter: audio.lm2:42960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42960)

  Source: [miniaudio.h:9663](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9663) · [LMX adapter: audio.lm2:42960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42960) · [miniaudio.h:9666](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9666) · [LMX adapter: audio.lm2:42960](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-42960)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_6b31b932c6b69d3c).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L40700)

  Retrieves a friendly name for a backend.

  **Call shape [`ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L40700):**

  ```lm2
  audio\miniaudio\ma_get_backend_name(input_backend)
  ```

  **Implementation in header:** [miniaudio.h:19616](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19616) · [LMX adapter: audio.lm2:40694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40694)

  Source: [miniaudio.h:9658](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9658) · [LMX adapter: audio.lm2:40694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40694) · [miniaudio.h:9661](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9661) · [LMX adapter: audio.lm2:40694](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40694)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d841b05b7c3681f3).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L47148)

  Retrieves compile-time enabled backends.

  **Call shape [`ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L47148):**

  ```lm2
  audio\miniaudio\ma_get_enabled_backends(input_pBackends input_backendCap input_pBackendCount)
  ```

  <details>
  <summary>Details from the library documentation</summary>

  Parameters
  ----------
  pBackends (out, optional)
  A pointer to the buffer that will receive the enabled backends. Set to NULL to retrieve the backend count. Setting
  the capacity of the buffer to `MA_BACKEND_COUNT` will guarantee it's large enough for all backends.

  backendCap (in)
  The capacity of the `pBackends` buffer.

  pBackendCount (out)
  A pointer to the variable that will receive the enabled backend count.

  Return Value
  ------------
  MA_SUCCESS if successful.
  MA_INVALID_ARGS if `pBackendCount` is NULL.
  MA_NO_SPACE if the capacity of `pBackends` is not large enough.

  If `MA_NO_SPACE` is returned, the `pBackends` buffer will be filled with `*pBackendCount` values.

  Thread Safety
  -------------
  Safe.

  Callback Safety
  ---------------
  Safe.

  Remarks
  -------
  If you want to retrieve the number of backends so you can determine the capacity of `pBackends` buffer, you can call
  this function with `pBackends` set to NULL.

  This will also enumerate the null backend. If you don't want to include this you need to check for `ma_backend_null`
  when you enumerate over the returned backends and handle it appropriately. Alternatively, you can disable it at
  compile time with `MA_NO_NULL`.

  The returned backends are determined based on compile time settings, not the platform it's currently running on. For
  example, PulseAudio will be returned if it was enabled at compile time, even when the user doesn't actually have
  PulseAudio installed.

  Example 1
  ---------
  The example below retrieves the enabled backend count using a fixed sized buffer allocated on the stack. The buffer is
  given a capacity of `MA_BACKEND_COUNT` which will guarantee it'll be large enough to store all available backends.
  Since `MA_BACKEND_COUNT` is always a relatively small value, this should be suitable for most scenarios.

  ```
  ma_backend enabledBackends[MA_BACKEND_COUNT];
  size_t enabledBackendCount;

  result = ma_get_enabled_backends(enabledBackends, MA_BACKEND_COUNT, &enabledBackendCount);
  if (result != MA_SUCCESS) {
  Failed to retrieve enabled backends. Should never happen in this example since all inputs are valid.
  }
  ```

  See Also
  --------
  ma_is_backend_enabled()

  </details>

  **Implementation in header:** [miniaudio.h:19762](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19762) · [LMX adapter: audio.lm2:47136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47136)

  Source: [miniaudio.h:9673](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9673) · [LMX adapter: audio.lm2:47136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47136) · [miniaudio.h:9744](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9744) · [LMX adapter: audio.lm2:47136](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-47136)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_d629b941e73aee8e).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L40710)

  Determines whether or not the given backend is available by the compilation environment.

  **Call shape [`ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L40710):**

  ```lm2
  audio\miniaudio\ma_is_backend_enabled(input_backend)
  ```

  **Implementation in header:** [miniaudio.h:19647](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19647) · [LMX adapter: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40704)

  Source: [miniaudio.h:9668](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9668) · [LMX adapter: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40704) · [miniaudio.h:9671](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9671) · [LMX adapter: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40704)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_50f6e010e9cfab2d).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L40716)

  Determines whether or not loopback mode is support by a backend.

  **Call shape [`ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L40716):**

  ```lm2
  audio\miniaudio\ma_is_loopback_supported(input_backend)
  ```

  **Implementation in header:** [miniaudio.h:19796](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-19796) · [LMX adapter: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40704)

  Source: [miniaudio.h:9746](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9746) · [LMX adapter: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40704) · [miniaudio.h:9749](../read.html?doc=third_party%2Flmx_c99_compact%2Fvendor%2Fminiaudio%2Fminiaudio.h&lang=en#line-9749) · [LMX adapter: audio.lm2:40704](../read.html?doc=docs%2Fcore_catalog%2Fbindings%2Faudio.lm2&lang=en#line-40704)

  [Full method reference](../../docs/core_catalog/bindings/help/media_miniaudio.md#method-capi_82dffdfe227b15af).

  **Further reading:** [DevDocs: Arithmetic types (related C types)](https://devdocs.io/c/language/arithmetic_types) · [Wikipedia: Digital audio](https://en.wikipedia.org/wiki/Digital_audio) · [Wikipedia: Digital recording](https://en.wikipedia.org/wiki/Digital_recording) · [Repository: miniaudio](https://github.com/mackron/miniaudio)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
