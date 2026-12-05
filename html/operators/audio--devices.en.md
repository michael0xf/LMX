# Devices and streams

Devices and streams — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A device connects a PCM stream to playback or capture. Select direction and format, prepare a configuration, initialize the device and start it. After stopping, release the device and application-owned contexts.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L48473) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L68605) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L69715) — Use this function to query if an audio device is paused.
- [`audio\AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L69716) — Use this function to query if an audio device associated with a stream is paused.
- [`audio\BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69717) — Bind a single audio stream to an audio device.
- [`audio\BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L69718) — Bind a list of audio streams to an audio device.
- [`audio\ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69719) — Clear any pending data in the stream.
- [`audio\CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69720) — Close a previously-opened audio device.
- [`audio\CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69722) — Create a new audio stream.
- [`audio\DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69723) — Free an audio stream.
- [`audio\FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69724) — Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.
- [`audio\GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69725) — Get the current channel map of an audio device.
- [`audio\GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L69726) — Get the current audio format of a specific audio device.
- [`audio\GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L69727) — Get the gain of an audio device.
- [`audio\GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L69728) — Get the human-readable name of a specific audio device.
- [`audio\GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L69733) — Get the number of converted/resampled bytes available.
- [`audio\GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L69734) — Get converted/resampled data from the stream.
- [`audio\GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L69735) — Query an audio stream for its currently-bound device.
- [`audio\GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L69736) — Query the current format of an audio stream.
- [`audio\GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L69737) — Get the frequency ratio of an audio stream.
- [`audio\GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L69738) — Get the gain of an audio stream.
- [`audio\GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69739) — Get the current input channel map of an audio stream.
- [`audio\GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69740) — Get the current output channel map of an audio stream.
- [`audio\GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L69741) — Get the properties associated with an audio stream.
- [`audio\GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L69742) — Get the number of bytes currently queued.
- [`audio\LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69750) — Lock an audio stream for serialized access.
- [`audio\OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69752) — Open a specific audio device.
- [`audio\OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L69753) — Convenience function for straightforward audio init for the common case.
- [`audio\PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69754) — Use this function to pause audio playback on a specified device.
- [`audio\PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L69755) — Use this function to pause audio playback on the audio device associated with an audio stream.
- [`audio\PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L69756) — Add data to the stream.
- [`audio\PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L69757) — Add external data to an audio stream without copying it.
- [`audio\PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L69758) — Add data to the stream with each channel in a separate array.
- [`audio\ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L69759) — Use this function to unpause audio playback on a specified device.
- [`audio\ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L69760) — Use this function to unpause audio playback on the audio device associated with an audio stream.
- [`audio\SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L69761) — Change the gain of an audio device.
- [`audio\SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L69763) — Change the input and output formats of an audio stream.
- [`audio\SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L69764) — Change the frequency ratio of an audio stream.
- [`audio\SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L69765) — Change the gain of an audio stream.
- [`audio\SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L69766) — Set a callback that runs when data is requested from an audio stream.
- [`audio\SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69767) — Set the current input channel map of an audio stream.
- [`audio\SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L69768) — Set the current output channel map of an audio stream.
- [`audio\SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L69769) — Set a callback that runs when data is added to an audio stream.
- [`audio\UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69770) — Unbind a single audio stream from its audio device.
- [`audio\UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L69771) — Unbind a list of audio streams from their audio devices.
- [`audio\UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L69772) — Unlock an audio stream for serialized access.
- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70208)
- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L70209)
- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L70210)
- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L70211)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70212)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L70213)
- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L70214)
- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L70215)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L70216)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L70217)
- [`audio\ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L70218)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L70219)
- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L70220)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70221)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L70222)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L70223)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L70224)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70225)
- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L70226)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L70227)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L70228)
- [`audio\ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L70229)
- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L70230)
- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70231)


<a id="family-audio-context"></a>
### Context and device selection

| Arguments | Meaning and use |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | miniaudio context and settings; `backends` lists `backendCount` allowed backends in selection order. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Device ID, type or index being queried. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Enumeration outputs: playback/capture device information and the corresponding array counts. |
| `callback`, `pUserData` | Device-enumeration callback and user data. |

- [`audio\GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L69729) — Use this function to get the name of a built in audio driver.
- [`audio\GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L69731) — Get a list of currently-connected audio playback devices.
- [`audio\GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L69732) — Get a list of currently-connected audio recording devices.
- [`audio\GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L69743) — Get the name of the current audio driver.
- [`audio\GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L69744) — Use this function to get the number of built-in audio drivers.
- [`audio\IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L69746) — Determine if an audio device is physical (instead of logical).
- [`audio\IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L69747) — Determine if an audio device is a playback device (instead of recording).
- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L70091)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L70092)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L70093)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L70094)
- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L70095)
- [`audio\ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L70096)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L70097)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L70098)
- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L70099)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L70313)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L70314)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L70317)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L70360)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L70361)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
