# WASI media and deferred events

`openMedia()` in `system/index.mjs` returns an isolated instance's C exports.
Call `SDL_Init` with `SDL_INIT_AUDIO` (16) or `SDL_INIT_EVENTS` (16384) to run
the SDL event queue and playback device. SDL software surfaces work without
a display. A native video window, microphone, OS timer threads and SDL-created
threads are unavailable in this reactor. Use the separate worker pool in
`threads/` for CPU work.

The WASI SDL audio driver produces signed little-endian stereo PCM at 48 kHz.
The caller supplies a sink. Open an SDL audio playback stream or use
`cs_init(48000, 0)` and start a sound. For each block allocate or reuse an
aligned 2048-byte guest buffer. Call `lmx_sdl_render_pcm(ptr, 2048)` and send
the returned bytes to an audio sink. One block contains 512 stereo frames.
A negative result signals an invalid buffer or inactive device. An example
including the WAV input and shutdown sequence is in `system/check.mjs`.

`openEvent()` in `event/index.mjs` returns a separate instance with a
single-owner libevent queue for in-memory evbuffer callbacks. A C program can
allocate a base with `event_base_new()`, attach an evbuffer callback with
`evbuffer_add_cb`, and enable `evbuffer_defer_callbacks` before appending data.
Run `event_base_loop(base, EVLOOP_NONBLOCK)` to process one batch, or
`event_base_dispatch(base)` to drain the queue. Release buffers before
`event_base_free(base)`. The host owns polling and time. This backend has no
socket bufferevents, timer registrations or cross-thread wakeups.
