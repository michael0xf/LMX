# Devices and streams

Devices and streams — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A device connects a PCM stream to playback or capture. Select direction and format, prepare a configuration, initialize the device and start it. After stopping, release the device and application-owned contexts.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\SDL_AudioDevicePaused`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43611) — Use this function to query if an audio device is paused.
- [`audio\SDL_AudioStreamDevicePaused`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43623) — Use this function to query if an audio device associated with a stream is paused.
- [`audio\SDL_BindAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43678) — Bind a single audio stream to an audio device.
- [`audio\SDL_BindAudioStreams`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L43691) — Bind a list of audio streams to an audio device.
- [`audio\SDL_ClearAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44087) — Clear any pending data in the stream.
- [`audio\SDL_CloseAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44189) — Close a previously-opened audio device.
- [`audio\SDL_CreateAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L44545) — Create a new audio stream.
- [`audio\SDL_DestroyAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45234) — Free an audio stream.
- [`audio\SDL_FlushAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L45878) — Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.
- [`audio\SDL_GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46450) — Get the current channel map of an audio device.
- [`audio\SDL_GetAudioDeviceFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46463) — Get the current audio format of a specific audio device.
- [`audio\SDL_GetAudioDeviceGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46477) — Get the gain of an audio device.
- [`audio\SDL_GetAudioDeviceName`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46489) — Get the human-readable name of a specific audio device.
- [`audio\SDL_GetAudioStreamAvailable`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46549) — Get the number of converted/resampled bytes available.
- [`audio\SDL_GetAudioStreamData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46561) — Get converted/resampled data from the stream.
- [`audio\SDL_GetAudioStreamDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46575) — Query an audio stream for its currently-bound device.
- [`audio\SDL_GetAudioStreamFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46587) — Query the current format of an audio stream.
- [`audio\SDL_GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46601) — Get the frequency ratio of an audio stream.
- [`audio\SDL_GetAudioStreamGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46613) — Get the gain of an audio stream.
- [`audio\SDL_GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46625) — Get the current input channel map of an audio stream.
- [`audio\SDL_GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46638) — Get the current output channel map of an audio stream.
- [`audio\SDL_GetAudioStreamProperties`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46651) — Get the properties associated with an audio stream.
- [`audio\SDL_GetAudioStreamQueued`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46663) — Get the number of bytes currently queued.
- [`audio\SDL_LockAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51631) — Lock an audio stream for serialized access.
- [`audio\SDL_OpenAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52051) — Open a specific audio device.
- [`audio\SDL_OpenAudioDeviceStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52064) — Convenience function for straightforward audio init for the common case.
- [`audio\SDL_PauseAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52251) — Use this function to pause audio playback on a specified device.
- [`audio\SDL_PauseAudioStreamDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52263) — Use this function to pause audio playback on the audio device associated with an audio stream.
- [`audio\SDL_PutAudioStreamData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52470) — Add data to the stream.
- [`audio\SDL_PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52484) — Add external data to an audio stream without copying it.
- [`audio\SDL_PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L52500) — Add data to the stream with each channel in a separate array.
- [`audio\SDL_ResumeAudioDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53625) — Use this function to unpause audio playback on a specified device.
- [`audio\SDL_ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L53637) — Use this function to unpause audio playback on the audio device associated with an audio stream.
- [`audio\SDL_SetAudioDeviceGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54048) — Change the gain of an audio device.
- [`audio\SDL_SetAudioStreamFormat`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54075) — Change the input and output formats of an audio stream.
- [`audio\SDL_SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54089) — Change the frequency ratio of an audio stream.
- [`audio\SDL_SetAudioStreamGain`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54102) — Change the gain of an audio stream.
- [`audio\SDL_SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54115) — Set a callback that runs when data is requested from an audio stream.
- [`audio\SDL_SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54129) — Set the current input channel map of an audio stream.
- [`audio\SDL_SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54143) — Set the current output channel map of an audio stream.
- [`audio\SDL_SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L54157) — Set a callback that runs when data is added to an audio stream.
- [`audio\SDL_UnbindAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56383) — Unbind a single audio stream from its audio device.
- [`audio\SDL_UnbindAudioStreams`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56395) — Unbind a list of audio streams from their audio devices.
- [`audio\SDL_UnlockAudioStream`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L56420) — Unlock an audio stream for serialized access.
- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11546)
- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11558)
- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11570)
- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11584)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11596)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11609)
- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11622)
- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11638)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11650)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11665)
- [`audio\ma_device_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11678)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11692)
- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11708)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11720)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11731)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11745)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11758)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11771)
- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11784)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11799)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11812)
- [`audio\ma_device_start`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11825)
- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11837)
- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L11849)


<a id="family-audio-context"></a>
### Context and device selection

| Arguments | Meaning and use |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | miniaudio context and settings; `backends` lists `backendCount` allowed backends in selection order. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Device ID, type or index being queried. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Enumeration outputs: playback/capture device information and the corresponding array counts. |
| `callback`, `pUserData` | Device-enumeration callback and user data. |

- [`audio\SDL_GetAudioDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46501) — Use this function to get the name of a built in audio driver.
- [`audio\SDL_GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46525) — Get a list of currently-connected audio playback devices.
- [`audio\SDL_GetAudioRecordingDevices`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46537) — Get a list of currently-connected audio recording devices.
- [`audio\SDL_GetCurrentAudioDriver`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L46863) — Get the name of the current audio driver.
- [`audio\SDL_GetNumAudioDrivers`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L41701) — Use this function to get the number of built-in audio drivers.
- [`audio\SDL_IsAudioDevicePhysical`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51297) — Determine if an audio device is physical (instead of logical).
- [`audio\SDL_IsAudioDevicePlayback`](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3#L51309) — Determine if an audio device is a playback device (instead of recording).
- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9916)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9927)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9941)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9956)
- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9972)
- [`audio\ma_context_init`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9984)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L9999)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10011)
- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L10022)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12945)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12958)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L12995)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13590)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/media_miniaudio.lm3#L13602)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
