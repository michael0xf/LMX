# Devices and streams

Devices and streams — the miniaudio and SDL 3 libraries.

[All operator groups](../operators.en.md) · [Audio](audio.en.md)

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

- `audio\SDL_AudioDevicePaused` — Use this function to query if an audio device is paused.
- `audio\SDL_AudioStreamDevicePaused` — Use this function to query if an audio device associated with a stream is paused.
- `audio\SDL_BindAudioStream` — Bind a single audio stream to an audio device.
- `audio\SDL_BindAudioStreams` — Bind a list of audio streams to an audio device.
- `audio\SDL_ClearAudioStream` — Clear any pending data in the stream.
- `audio\SDL_CloseAudioDevice` — Close a previously-opened audio device.
- `audio\SDL_CreateAudioStream` — Create a new audio stream.
- `audio\SDL_DestroyAudioStream` — Free an audio stream.
- `audio\SDL_FlushAudioStream` — Tell the stream that you're done sending data, and anything being buffered should be converted/resampled and made available immediately.
- `audio\SDL_GetAudioDeviceChannelMap` — Get the current channel map of an audio device.
- `audio\SDL_GetAudioDeviceFormat` — Get the current audio format of a specific audio device.
- `audio\SDL_GetAudioDeviceGain` — Get the gain of an audio device.
- `audio\SDL_GetAudioDeviceName` — Get the human-readable name of a specific audio device.
- `audio\SDL_GetAudioStreamAvailable` — Get the number of converted/resampled bytes available.
- `audio\SDL_GetAudioStreamData` — Get converted/resampled data from the stream.
- `audio\SDL_GetAudioStreamDevice` — Query an audio stream for its currently-bound device.
- `audio\SDL_GetAudioStreamFormat` — Query the current format of an audio stream.
- `audio\SDL_GetAudioStreamFrequencyRatio` — Get the frequency ratio of an audio stream.
- `audio\SDL_GetAudioStreamGain` — Get the gain of an audio stream.
- `audio\SDL_GetAudioStreamInputChannelMap` — Get the current input channel map of an audio stream.
- `audio\SDL_GetAudioStreamOutputChannelMap` — Get the current output channel map of an audio stream.
- `audio\SDL_GetAudioStreamProperties` — Get the properties associated with an audio stream.
- `audio\SDL_GetAudioStreamQueued` — Get the number of bytes currently queued.
- `audio\SDL_LockAudioStream` — Lock an audio stream for serialized access.
- `audio\SDL_OpenAudioDevice` — Open a specific audio device.
- `audio\SDL_OpenAudioDeviceStream` — Convenience function for straightforward audio init for the common case.
- `audio\SDL_PauseAudioDevice` — Use this function to pause audio playback on a specified device.
- `audio\SDL_PauseAudioStreamDevice` — Use this function to pause audio playback on the audio device associated with an audio stream.
- `audio\SDL_PutAudioStreamData` — Add data to the stream.
- `audio\SDL_PutAudioStreamDataNoCopy` — Add external data to an audio stream without copying it.
- `audio\SDL_PutAudioStreamPlanarData` — Add data to the stream with each channel in a separate array.
- `audio\SDL_ResumeAudioDevice` — Use this function to unpause audio playback on a specified device.
- `audio\SDL_ResumeAudioStreamDevice` — Use this function to unpause audio playback on the audio device associated with an audio stream.
- `audio\SDL_SetAudioDeviceGain` — Change the gain of an audio device.
- `audio\SDL_SetAudioStreamFormat` — Change the input and output formats of an audio stream.
- `audio\SDL_SetAudioStreamFrequencyRatio` — Change the frequency ratio of an audio stream.
- `audio\SDL_SetAudioStreamGain` — Change the gain of an audio stream.
- `audio\SDL_SetAudioStreamGetCallback` — Set a callback that runs when data is requested from an audio stream.
- `audio\SDL_SetAudioStreamInputChannelMap` — Set the current input channel map of an audio stream.
- `audio\SDL_SetAudioStreamOutputChannelMap` — Set the current output channel map of an audio stream.
- `audio\SDL_SetAudioStreamPutCallback` — Set a callback that runs when data is added to an audio stream.
- `audio\SDL_UnbindAudioStream` — Unbind a single audio stream from its audio device.
- `audio\SDL_UnbindAudioStreams` — Unbind a list of audio streams from their audio devices.
- `audio\SDL_UnlockAudioStream` — Unlock an audio stream for serialized access.
- `audio\ma_device_config_init`
- `audio\ma_device_get_context`
- `audio\ma_device_get_info`
- `audio\ma_device_get_log`
- `audio\ma_device_get_master_volume`
- `audio\ma_device_get_master_volume_db`
- `audio\ma_device_get_name`
- `audio\ma_device_get_state`
- `audio\ma_device_handle_backend_data_callback`
- `audio\ma_device_id_equal`
- `audio\ma_device_init`
- `audio\ma_device_init_ex`
- `audio\ma_device_is_started`
- `audio\ma_device_job_thread_config_init`
- `audio\ma_device_job_thread_init`
- `audio\ma_device_job_thread_next`
- `audio\ma_device_job_thread_post`
- `audio\ma_device_job_thread_uninit`
- `audio\ma_device_post_init`
- `audio\ma_device_set_master_volume`
- `audio\ma_device_set_master_volume_db`
- `audio\ma_device_start`
- `audio\ma_device_stop`
- `audio\ma_device_uninit`


<a id="family-audio-context"></a>
### Context and device selection

- `audio\SDL_GetAudioDriver` — Use this function to get the name of a built in audio driver.
- `audio\SDL_GetAudioPlaybackDevices` — Get a list of currently-connected audio playback devices.
- `audio\SDL_GetAudioRecordingDevices` — Get a list of currently-connected audio recording devices.
- `audio\SDL_GetCurrentAudioDriver` — Get the name of the current audio driver.
- `audio\SDL_GetNumAudioDrivers` — Use this function to get the number of built-in audio drivers.
- `audio\SDL_IsAudioDevicePhysical` — Determine if an audio device is physical (instead of logical).
- `audio\SDL_IsAudioDevicePlayback` — Determine if an audio device is a playback device (instead of recording).
- `audio\ma_context_config_init`
- `audio\ma_context_enumerate_devices`
- `audio\ma_context_get_device_info`
- `audio\ma_context_get_devices`
- `audio\ma_context_get_log`
- `audio\ma_context_init`
- `audio\ma_context_is_loopback_supported`
- `audio\ma_context_sizeof`
- `audio\ma_context_uninit`
- `audio\ma_get_backend_from_name`
- `audio\ma_get_backend_name`
- `audio\ma_get_enabled_backends`
- `audio\ma_is_backend_enabled`
- `audio\ma_is_loopback_supported`


[All operator groups](../operators.en.md) · [Audio](audio.en.md)
