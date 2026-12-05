# Devices and streams

Devices and streams — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

Group: `audio`.

| Library | Help | Adapters | Catalog |
| --- | --- | --- | --- |
| miniaudio | [Help](../../docs/core_catalog/bindings/media_miniaudio.help.lmx) | [Adapters](../../docs/core_catalog/bindings/media_miniaudio.lm3) | [Catalog](../../docs/core_catalog/catalog/media_miniaudio.lmx) |
| SDL 3 | [Help](../../docs/core_catalog/bindings/platform_extra_sdl3.help.lmx) | [Adapters](../../docs/core_catalog/bindings/platform_extra_sdl3.lm3) | [Catalog](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx) |

<a id="purpose-devices"></a>
## Devices and streams

- [`audio\SDL_AudioDevicePaused`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4681) — Use this function to query if an audio device is paused.
- [`audio\SDL_AudioStreamDevicePaused`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4687) — Use this function to query if an audio device associated with a stream is paused.
- [`audio\SDL_BindAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4697) — Bind a single audio stream to an audio device.
- [`audio\SDL_BindAudioStreams`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4698) — Bind a list of audio streams to an audio device.
- [`audio\SDL_ClearAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4739) — Clear any pending data in the stream.
- [`audio\SDL_CloseAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4749) — Close a previously-opened audio device.
- [`audio\SDL_CreateAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4783) — Create a new audio stream.
- [`audio\SDL_DestroyAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4858) — Free an audio stream.
- [`audio\SDL_FlushAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L4928) — Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.
- [`audio\SDL_GetAudioDeviceChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5035) — Get the current channel map of an audio device.
- [`audio\SDL_GetAudioDeviceFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5036) — Get the current audio format of a specific audio device.
- [`audio\SDL_GetAudioDeviceGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5037) — Get the gain of an audio device.
- [`audio\SDL_GetAudioDeviceName`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5038) — Get the human-readable name of a specific audio device.
- [`audio\SDL_GetAudioDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5039) — Use this function to get the name of a built in audio driver.
- [`audio\SDL_GetAudioPlaybackDevices`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5041) — Get a list of currently-connected audio playback devices.
- [`audio\SDL_GetAudioRecordingDevices`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5042) — Get a list of currently-connected audio recording devices.
- [`audio\SDL_GetAudioStreamAvailable`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5043) — Get the number of converted/resampled bytes available.
- [`audio\SDL_GetAudioStreamData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5044) — Get converted/resampled data from the stream.
- [`audio\SDL_GetAudioStreamDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5045) — Query an audio stream for its currently-bound device.
- [`audio\SDL_GetAudioStreamFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5046) — Query the current format of an audio stream.
- [`audio\SDL_GetAudioStreamFrequencyRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5047) — Get the frequency ratio of an audio stream.
- [`audio\SDL_GetAudioStreamGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5048) — Get the gain of an audio stream.
- [`audio\SDL_GetAudioStreamInputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5049) — Get the current input channel map of an audio stream.
- [`audio\SDL_GetAudioStreamOutputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5050) — Get the current output channel map of an audio stream.
- [`audio\SDL_GetAudioStreamProperties`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5051) — Get the properties associated with an audio stream.
- [`audio\SDL_GetAudioStreamQueued`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5052) — Get the number of bytes currently queued.
- [`audio\SDL_GetCurrentAudioDriver`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5073) — Get the name of the current audio driver.
- [`audio\SDL_GetNumAudioDrivers`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5233) — Use this function to get the number of built-in audio drivers.
- [`audio\SDL_IsAudioDevicePhysical`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5500) — Determine if an audio device is physical (instead of logical).
- [`audio\SDL_IsAudioDevicePlayback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5501) — Determine if an audio device is a playback device (instead of recording).
- [`audio\SDL_LockAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5575) — Lock an audio stream for serialized access.
- [`audio\SDL_OpenAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5645) — Open a specific audio device.
- [`audio\SDL_OpenAudioDeviceStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5646) — Convenience function for straightforward audio init for the common case.
- [`audio\SDL_PauseAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5669) — Use this function to pause audio playback on a specified device.
- [`audio\SDL_PauseAudioStreamDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5670) — Use this function to pause audio playback on the audio device associated with an audio stream.
- [`audio\SDL_PutAudioStreamData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5688) — Add data to the stream.
- [`audio\SDL_PutAudioStreamDataNoCopy`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5689) — Add external data to an audio stream without copying it.
- [`audio\SDL_PutAudioStreamPlanarData`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5690) — Add data to the stream with each channel in a separate array.
- [`audio\SDL_ResumeAudioDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5833) — Use this function to unpause audio playback on a specified device.
- [`audio\SDL_ResumeAudioStreamDevice`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5834) — Use this function to unpause audio playback on the audio device associated with an audio stream.
- [`audio\SDL_SetAudioDeviceGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5887) — Change the gain of an audio device.
- [`audio\SDL_SetAudioStreamFormat`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5889) — Change the input and output formats of an audio stream.
- [`audio\SDL_SetAudioStreamFrequencyRatio`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5890) — Change the frequency ratio of an audio stream.
- [`audio\SDL_SetAudioStreamGain`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5891) — Change the gain of an audio stream.
- [`audio\SDL_SetAudioStreamGetCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5892) — Set a callback that runs when data is requested from an audio stream.
- [`audio\SDL_SetAudioStreamInputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5893) — Set the current input channel map of an audio stream.
- [`audio\SDL_SetAudioStreamOutputChannelMap`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5894) — Set the current output channel map of an audio stream.
- [`audio\SDL_SetAudioStreamPutCallback`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L5895) — Set a callback that runs when data is added to an audio stream.
- [`audio\SDL_UnbindAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6093) — Unbind a single audio stream from its audio device.
- [`audio\SDL_UnbindAudioStreams`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6094) — Unbind a list of audio streams from their audio devices.
- [`audio\SDL_UnlockAudioStream`](../../docs/core_catalog/catalog/platform_extra_sdl3.lmx#L6098) — Unlock an audio stream for serialized access.
- [`audio\ma_context_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1363)
- [`audio\ma_context_enumerate_devices`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1367)
- [`audio\ma_context_get_device_info`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1394)
- [`audio\ma_context_get_devices`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1419)
- [`audio\ma_context_get_log`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1422)
- [`audio\ma_context_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1425)
- [`audio\ma_context_is_loopback_supported`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1446)
- [`audio\ma_context_sizeof`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1453)
- [`audio\ma_context_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1455)
- [`audio\ma_decoding_backend_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1643)
- [`audio\ma_device_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1742)
- [`audio\ma_device_get_context`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1754)
- [`audio\ma_device_get_info`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1755)
- [`audio\ma_device_get_log`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1757)
- [`audio\ma_device_get_master_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1758)
- [`audio\ma_device_get_master_volume_db`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1759)
- [`audio\ma_device_get_name`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1760)
- [`audio\ma_device_get_state`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1761)
- [`audio\ma_device_handle_backend_data_callback`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1763)
- [`audio\ma_device_id_equal`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1764)
- [`audio\ma_device_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1766)
- [`audio\ma_device_init_ex`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1783)
- [`audio\ma_device_is_started`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1790)
- [`audio\ma_device_job_thread_config_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1792)
- [`audio\ma_device_job_thread_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1794)
- [`audio\ma_device_job_thread_next`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1795)
- [`audio\ma_device_job_thread_post`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1796)
- [`audio\ma_device_job_thread_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1797)
- [`audio\ma_device_post_init`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1804)
- [`audio\ma_device_set_master_volume`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1821)
- [`audio\ma_device_set_master_volume_db`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1822)
- [`audio\ma_device_start`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1827)
- [`audio\ma_device_stop`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1843)
- [`audio\ma_device_uninit`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L1862)
- [`audio\ma_get_backend_from_name`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2713)
- [`audio\ma_get_backend_name`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2714)
- [`audio\ma_get_enabled_backends`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2725)
- [`audio\ma_is_backend_enabled`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2796)
- [`audio\ma_is_loopback_supported`](../../docs/core_catalog/catalog/media_miniaudio.lmx#L2807)

[All operator groups](../operators.en.md) · [Audio](audio.en.md)
