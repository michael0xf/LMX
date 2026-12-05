# Devices and streams

Devices and streams — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Tables use native parameter names. [LMX field names, adapter calls and results](../operators.en.md#adapter-use).

Group: `audio`.

A device connects a PCM stream to playback or capture. Select direction and format, prepare a configuration, initialize the device and start it. After stopping, release the device and application-owned contexts.

| Library | Help | Adapters | What it does |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L43170) | Create audio devices and process PCM with explicit ownership; scalar gain conversion needs no audio device. |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/audio.lm2#L61224) | SDL3 provides platform, input, audio and graphics services together with portable standard-library utilities. |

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

- [`audio\AudioDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L61513) — Use this function to query if an audio device is paused.
- [`audio\AudioStreamDevicePaused`](../../docs/core_catalog/bindings/audio.lm2#L61613) — Use this function to query if an audio device associated with a stream is paused.
- [`audio\BindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61289) — Bind a single audio stream to an audio device.
- [`audio\BindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L61302) — Bind a list of audio streams to an audio device.
- [`audio\ClearAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61618) — Clear any pending data in the stream.
- [`audio\CloseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61518) — Close a previously-opened audio device.
- [`audio\CreateAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61603) — Create a new audio stream.
- [`audio\DestroyAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61623) — Free an audio stream.
- [`audio\FlushAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61628) — Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.
- [`audio\GetAudioDeviceChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61267) — Get the current channel map of an audio device.
- [`audio\GetAudioDeviceFormat`](../../docs/core_catalog/bindings/audio.lm2#L61329) — Get the current audio format of a specific audio device.
- [`audio\GetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L61523) — Get the gain of an audio device.
- [`audio\GetAudioDeviceName`](../../docs/core_catalog/bindings/audio.lm2#L61528) — Get the human-readable name of a specific audio device.
- [`audio\GetAudioStreamAvailable`](../../docs/core_catalog/bindings/audio.lm2#L61633) — Get the number of converted/resampled bytes available.
- [`audio\GetAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L61410) — Get converted/resampled data from the stream.
- [`audio\GetAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L61638) — Query an audio stream for its currently-bound device.
- [`audio\GetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L61711) — Query the current format of an audio stream.
- [`audio\GetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L61643) — Get the frequency ratio of an audio stream.
- [`audio\GetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L61648) — Get the gain of an audio stream.
- [`audio\GetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61694) — Get the current input channel map of an audio stream.
- [`audio\GetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61699) — Get the current output channel map of an audio stream.
- [`audio\GetAudioStreamProperties`](../../docs/core_catalog/bindings/audio.lm2#L61653) — Get the properties associated with an audio stream.
- [`audio\GetAudioStreamQueued`](../../docs/core_catalog/bindings/audio.lm2#L61658) — Get the number of bytes currently queued.
- [`audio\LockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61663) — Lock an audio stream for serialized access.
- [`audio\OpenAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61278) — Open a specific audio device.
- [`audio\OpenAudioDeviceStream`](../../docs/core_catalog/bindings/audio.lm2#L61316) — Convenience function for straightforward audio init for the common case.
- [`audio\PauseAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61543) — Use this function to pause audio playback on a specified device.
- [`audio\PauseAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L61668) — Use this function to pause audio playback on the audio device associated with an audio stream.
- [`audio\PutAudioStreamData`](../../docs/core_catalog/bindings/audio.lm2#L61415) — Add data to the stream.
- [`audio\PutAudioStreamDataNoCopy`](../../docs/core_catalog/bindings/audio.lm2#L61477) — Add external data to an audio stream without copying it.
- [`audio\PutAudioStreamPlanarData`](../../docs/core_catalog/bindings/audio.lm2#L61446) — Add data to the stream with each channel in a separate array.
- [`audio\ResumeAudioDevice`](../../docs/core_catalog/bindings/audio.lm2#L61548) — Use this function to unpause audio playback on a specified device.
- [`audio\ResumeAudioStreamDevice`](../../docs/core_catalog/bindings/audio.lm2#L61673) — Use this function to unpause audio playback on the audio device associated with an audio stream.
- [`audio\SetAudioDeviceGain`](../../docs/core_catalog/bindings/audio.lm2#L61242) — Change the gain of an audio device.
- [`audio\SetAudioStreamFormat`](../../docs/core_catalog/bindings/audio.lm2#L61716) — Change the input and output formats of an audio stream.
- [`audio\SetAudioStreamFrequencyRatio`](../../docs/core_catalog/bindings/audio.lm2#L61367) — Change the frequency ratio of an audio stream.
- [`audio\SetAudioStreamGain`](../../docs/core_catalog/bindings/audio.lm2#L61356) — Change the gain of an audio stream.
- [`audio\SetAudioStreamGetCallback`](../../docs/core_catalog/bindings/audio.lm2#L61392) — Set a callback that runs when data is requested from an audio stream.
- [`audio\SetAudioStreamInputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61427) — Set the current input channel map of an audio stream.
- [`audio\SetAudioStreamOutputChannelMap`](../../docs/core_catalog/bindings/audio.lm2#L61432) — Set the current output channel map of an audio stream.
- [`audio\SetAudioStreamPutCallback`](../../docs/core_catalog/bindings/audio.lm2#L61397) — Set a callback that runs when data is added to an audio stream.
- [`audio\UnbindAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61678) — Unbind a single audio stream from its audio device.
- [`audio\UnbindAudioStreams`](../../docs/core_catalog/bindings/audio.lm2#L61379) — Unbind a list of audio streams from their audio devices.
- [`audio\UnlockAudioStream`](../../docs/core_catalog/bindings/audio.lm2#L61683) — Unlock an audio stream for serialized access.
- [`audio\ma_device_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47495)
- [`audio\ma_device_get_context`](../../docs/core_catalog/bindings/audio.lm2#L49285)
- [`audio\ma_device_get_info`](../../docs/core_catalog/bindings/audio.lm2#L45969)
- [`audio\ma_device_get_log`](../../docs/core_catalog/bindings/audio.lm2#L49290)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L49337)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L49326)
- [`audio\ma_device_get_name`](../../docs/core_catalog/bindings/audio.lm2#L45569)
- [`audio\ma_device_get_state`](../../docs/core_catalog/bindings/audio.lm2#L49295)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/bindings/audio.lm2#L46227)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/bindings/audio.lm2#L47659)
- [`audio\ma_device_init`](../../docs/core_catalog/bindings/audio.lm2#L48765)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/bindings/audio.lm2#L43268)
- [`audio\ma_device_is_started`](../../docs/core_catalog/bindings/audio.lm2#L49300)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47325)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/bindings/audio.lm2#L48040)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/bindings/audio.lm2#L49924)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/bindings/audio.lm2#L49929)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49913)
- [`audio\ma_device_post_init`](../../docs/core_catalog/bindings/audio.lm2#L45465)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/bindings/audio.lm2#L43871)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/bindings/audio.lm2#L43860)
- [`audio\ma_device_start`](../../docs/core_catalog/bindings/audio.lm2#L49305)
- [`audio\ma_device_stop`](../../docs/core_catalog/bindings/audio.lm2#L49310)
- [`audio\ma_device_uninit`](../../docs/core_catalog/bindings/audio.lm2#L49315)


<a id="family-audio-context"></a>
### Context and device selection

| Arguments | Meaning and use |
| --- | --- |
| `pContext`, `pConfig`, `backends`, `backendCount` | miniaudio context and settings; `backends` lists `backendCount` allowed backends in selection order. |
| `devid`, `pDeviceID`, `deviceType`, `index` | Device ID, type or index being queried. |
| `pDeviceInfo`, `ppPlaybackDeviceInfos`, `pPlaybackDeviceCount`, `ppCaptureDeviceInfos`, `pCaptureDeviceCount` | Enumeration outputs: playback/capture device information and the corresponding array counts. |
| `callback`, `pUserData` | Device-enumeration callback and user data. |

- [`audio\GetAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L61230) — Use this function to get the name of a built in audio driver.
- [`audio\GetAudioPlaybackDevices`](../../docs/core_catalog/bindings/audio.lm2#L61574) — Get a list of currently-connected audio playback devices.
- [`audio\GetAudioRecordingDevices`](../../docs/core_catalog/bindings/audio.lm2#L61579) — Get a list of currently-connected audio recording devices.
- [`audio\GetCurrentAudioDriver`](../../docs/core_catalog/bindings/audio.lm2#L61502) — Get the name of the current audio driver.
- [`audio\GetNumAudioDrivers`](../../docs/core_catalog/bindings/audio.lm2#L61725) — Use this function to get the number of built-in audio drivers.
- [`audio\IsAudioDevicePhysical`](../../docs/core_catalog/bindings/audio.lm2#L61533) — Determine if an audio device is physical (instead of logical).
- [`audio\IsAudioDevicePlayback`](../../docs/core_catalog/bindings/audio.lm2#L61538) — Determine if an audio device is a playback device (instead of recording).
- [`audio\ma_context_config_init`](../../docs/core_catalog/bindings/audio.lm2#L47300)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/bindings/audio.lm2#L44588)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/bindings/audio.lm2#L45439)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/bindings/audio.lm2#L48779)
- [`audio\ma_context_get_log`](../../docs/core_catalog/bindings/audio.lm2#L48743)
- [`audio\ma_context_init`](../../docs/core_catalog/bindings/audio.lm2#L43253)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L48748)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/bindings/audio.lm2#L47305)
- [`audio\ma_context_uninit`](../../docs/core_catalog/bindings/audio.lm2#L48753)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/bindings/audio.lm2#L47885)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/bindings/audio.lm2#L47376)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/bindings/audio.lm2#L47163)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/bindings/audio.lm2#L47381)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/bindings/audio.lm2#L47386)


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
